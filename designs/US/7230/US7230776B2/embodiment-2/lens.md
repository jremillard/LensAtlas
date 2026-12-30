# Image scanning lens, six elements

- lens: US7230776B2/embodiment-2
- source: US7230776B2
- example: Table 2 in text.md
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

- Object at a distance of 226.9 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.35 | 1.42 | 1.54814 / 45.8 | element 1 |
| 2 | 8.76 | 0.89 | air |  |
| 3 | 9.6 | 5.38 | 1.618 / 63.4 | element 2 |
| 4 | -19.61 | 0.95 | 1.51823 / 59 | cemented, element 3 |
| 5 | 17.63 | 1.7 | air |  |
| 6 | infinity | 2.01 | air | stop |
| 7 | -20.27 | 1.08 | 1.48749 / 70.1 | element 4 |
| 8 | 14.96 | 6.67 | 1.603 / 65.5 | cemented, element 5 |
| 9 | -10.15 | 0.86 | air |  |
| 10 | -8.93 | 0.89 | 1.6134 / 44.3 | element 6 |
| 11 | -17.99 | 48.9411 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 47.3 | mm | 0.28 | printed | Table 2 in text.md |
| magnification | magnification | object at the distance below | -0.25 |  | 0.002 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 226.9 mm is the calculated distance for the printed
  magnification of -0.25.
- The patent also prints the indices for the g, F and C lines and for 850 nm. They are in text.md.
  The Abbe numbers here are calculated from them.
- The printed conditions f1/f = -0.68 and f23/f = 0.45 follow within 0.01.
- The calculated focal length is 47.08 mm, 0.5 % less than printed. In the other three embodiments
  it is within 0.2 %.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
