# Triplet with rear diaphragm for a camera with a bent film, f = 27.5 mm, F/6.7

- lens: US5541692A/example-9
- source: US5541692A
- example: Example 9
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 6.7
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: AI

## Description

A simple three-lens objective by Konica for a very small camera for roll film. The diaphragm stands
behind the lens. The film is bent lengthwise like a part of a cylinder, because the sharp picture of
so simple a lens is bent too. The second and third lens are of plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: a film bent along its length with the radius -150. The patent does not print its
  distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.74 | 2.45 | 1.62280 / 57.0 |  |
| 2 | 19.695 | 0.75 | air |  |
| 3 | -37.567 | 0.9 | 1.58300 / 30.0 |  |
| 4 | 9.676 | 0.72 | air | asphere |
| 5 | 17.06 | 1.32 | 1.49200 / 57.0 |  |
| 6 | -18.006 | 0.35 | air |  |
| 7 | infinity | 21.94299 | air | diaphragm, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.5 | mm | 0.11 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table marks surface 4 as aspheric, but the patent gives no aspheric terms for this example.
  They are missing here.
- Field: half the printed diagonal of the picture, 43.2 mm.
- The film is a part of a cylinder; its ends are nearer to the lens. In the short direction it is
  straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
