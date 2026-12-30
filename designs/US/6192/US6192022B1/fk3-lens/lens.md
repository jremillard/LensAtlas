# Second lens of a high-aperture disc objective, 1 element, NA 0.85

- lens: US6192022B1/fk3-lens
- source: US6192022B1
- example: Paragraph 25 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.85
- wavelength_um: 0.65
- reading: AI

## Description

The small front lens of an optical disc objective by Philips. A normal objective sends converging
light onto it, and this plano-convex lens makes the light converge faster, up to an aperture of
0.85. It is close to the disc, 0.1 mm away, and is made so that it may sit a little off center.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.

## System

- Object at a distance of -1.63148 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.539.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.25 | 1.25 | 1.46 | plano-convex lens, element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | infinity | 0.1 | 1.5806 | cover layer of the disc |
| 4 | infinity | 0 | air | recorded layer |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.6232 |  | 0.004 | printed | paragraph 25 in text.md |
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.001 | printed | paragraph 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture is printed for the side of the disc, 0.85 in air. A real ray that arrives
  there with 0.85 has 0.539 in front of the lens.
- The light that arrives is already converging, so the object is virtual: it lies behind surface 1
  and its distance is negative. The distance is calculated so that the image falls on the recorded
  layer.
- The patent prints n B = 0.985, the magnification of the lens times the index of the cover layer
  (1.5806). The table gives 0.9876.
- The glass is FK3 from Schott, with the printed index 1.46. The normal objective before this lens
  is not described with numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
