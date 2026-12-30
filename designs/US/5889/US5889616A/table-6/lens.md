# Camera viewfinder eyepiece, 2 plastic elements, 60.05 mm

- lens: US5889616A/table-6
- source: US5889616A
- example: Embodiment 6, table 6
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.05
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera with mirrors instead of a glass prism, by Nikon. A thick
hollow lens of polycarbonate near the eye and an aspheric acrylic lens make a short focal length
with a long way behind it, so that the picture looks large.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Field: image heights up to 15.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air | eye |
| 2 | -15.0751 | 9.8 | 1.58518 / 30.24 | element 1 |
| 3 | -25.8934 | 0.2 | air |  |
| 4 | 162.4552 | 4.8 | 1.49108 / 57.57 | element 2 |
| 5 | -26.2157 | 72.431 | air | asphere |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 5 | -0.7586 | 6.9118E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.05 | mm | 0.2402 | printed | table 6 |
| bf | distance from the last surface to the image |  | 72.431 | mm | 0.02 | printed | table 6, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the eye is set to -1 dioptre (A = -1.00), so the light is given as spreading from
  a point 1000 mm away. With it the light meets within 0.005 mm of the printed place.
- Stop: the eye point.
- Field: Y = 15.90 is called the size of the screen and is read as the image height.
- The patent writes the conic with 1 - κ, so K = κ - 1.
- The heading of the table prints an eye distance of 16.0, the first row 15.0. The row is used; no
  expected value depends on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
