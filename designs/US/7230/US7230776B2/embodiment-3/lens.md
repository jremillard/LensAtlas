# Image scanning lens, six elements

- lens: US7230776B2/embodiment-3
- source: US7230776B2
- example: Table 3 in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 47.3
- f_number: 6.0
- half_field_deg: 24.55
- wavelength_um: 0.5876
- reading: AI

## Description

Lens for image scanners, six elements in two groups about the stop, corrected from the g line to 850
nm. By Fujinon Corporation, from the patent "Image scanning lens and image reader that uses same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 227.6 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.69 | 2.21 | 1.54814 / 45.8 | element 1 |
| 2 | 8.27 | 0.78 | air |  |
| 3 | 9.1 | 5.4 | 1.603 / 65.5 | element 2 |
| 4 | -16.92 | 0.76 | 1.5168 / 64.2 | cemented, element 3 |
| 5 | 18.23 | 1.38 | air |  |
| 6 | infinity | 2.31 | air | stop |
| 7 | -20.33 | 0.96 | 1.48749 / 70.1 | element 4 |
| 8 | 14.63 | 6.26 | 1.603 / 65.5 | cemented, element 5 |
| 9 | -9.73 | 0.9 | air |  |
| 10 | -8.65 | 0.9 | 1.6134 / 44.3 | element 6 |
| 11 | -17.7 | 49.3127 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 47.3 | mm | 0.28 | printed | Table 3 in text.md |
| magnification | magnification | object at the distance below | -0.25 |  | 0.002 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 227.6 mm is the calculated distance for the printed
  magnification of -0.25.
- The patent also prints the indices for the g, F and C lines and for 850 nm. They are in text.md.
  The Abbe numbers here are calculated from them.
- The printed conditions f1/f = -0.62 and f23/f = 0.43 follow within 0.01.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
