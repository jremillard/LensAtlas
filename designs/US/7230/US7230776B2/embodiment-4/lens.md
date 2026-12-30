# Image scanning lens, six elements

- lens: US7230776B2/embodiment-4
- source: US7230776B2
- example: Table 4 in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 47.3
- f_number: 6.0
- half_field_deg: 24.4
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

- Object at a distance of 229.4 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.19 | 0.89 | 1.54814 / 45.8 | element 1 |
| 2 | 9.29 | 0.74 | air |  |
| 3 | 10.75 | 5.87 | 1.618 / 63.4 | element 2 |
| 4 | -30.87 | 0.76 | 1.51742 / 52.4 | cemented, element 3 |
| 5 | 15.06 | 2.06 | air |  |
| 6 | infinity | 1.92 | air | stop |
| 7 | -24.48 | 0.76 | 1.48749 / 70.1 | element 4 |
| 8 | 15.48 | 7.01 | 1.618 / 63.4 | cemented, element 5 |
| 9 | -9.92 | 0.81 | air |  |
| 10 | -9.07 | 0.89 | 1.54814 / 45.8 | element 6 |
| 11 | -24.64 | 48.3558 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 47.3 | mm | 0.28 | printed | Table 4 in text.md |
| magnification | magnification | object at the distance below | -0.25 |  | 0.002 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 229.4 mm is the calculated distance for the printed
  magnification of -0.25.
- The patent also prints the indices for the g, F and C lines and for 850 nm. They are in text.md.
  The Abbe numbers here are calculated from them.
- The printed conditions f1/f = -0.97 and f23/f = 0.62 follow within 0.01.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
