# Zoom lens, 13 elements, 7.7 to 21.83 mm, f/2 to 4.5

- lens: US6414791B1/embodiment-2
- source: US6414791B1
- example: Numerical Value Embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.7 to 21.83
- f_number: 2 to 4.5
- half_field_deg: 10.65 to 3.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for photographing a
stereoscopic image, zoom lens and image pickup optical system". It has 13 elements with spherical
surfaces only. The focal length is 7.7 to 21.83 mm at f/2 to 4.5, with a half field of 10.65 to 3.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d25 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 7.7 | 2 | 10.65 | 39.53 | 1.49 | 1.06 | 2.026647 |
| 2 | 12.48 | not given | not given | 19.03 | 12.68 | 10.38 | 2.031178 |
| 3 | 21.83 | 4.5 | 3.9 | 3.57 | 7.61 | 30.91 | 2.062122 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.776 | 1.83 | 1.80518 / 25.4 | element 1 |
| 2 | -25.186 | 0.15 | air |  |
| 3 | -72.09 | 0.6 | 1.883 / 40.8 | element 2 |
| 4 | 10.635 | 20.02 | air |  |
| 5 | infinity | 6.53 | air | stop |
| 6 | -17.316 | 2.28 | 1.834 / 37.2 | element 3 |
| 7 | -12.117 | 0.8 | 1.48749 / 70.2 | element 4 |
| 8 | -29.752 | d8 | air |  |
| 9 | -16.89 | 1.4 | 1.60342 / 38 | element 5 |
| 10 | -19.588 | 0.15 | air |  |
| 11 | -225.635 | 3.62 | 1.497 / 81.5 | element 6 |
| 12 | -40.744 | 0.16 | air |  |
| 13 | 143.29 | 3.53 | 1.497 / 81.5 | element 7 |
| 14 | -93.501 | d14 | air |  |
| 15 | 20.469 | 9.6 | 1.497 / 81.5 | element 8 |
| 16 | -118.264 | 0.38 | air |  |
| 17 | 79.804 | 3.25 | 1.48749 / 70.2 | element 9 |
| 18 | -187.608 | 0.95 | air |  |
| 19 | -65.602 | 1.3 | 1.7725 / 49.6 | element 10 |
| 20 | 90.168 | 1.21 | air |  |
| 21 | 63.318 | 1.2 | 1.834 / 37.2 | element 11 |
| 22 | 11.129 | 9.2 | 1.60311 / 60.6 | element 12 |
| 23 | -21.899 | 0.4 | air |  |
| 24 | -18.428 | 1 | 1.7859 / 44.2 | element 13 |
| 25 | -71.127 | d25 | air |  |
| 26 | infinity | 1.6 | 1.51633 / 64.1 | filter or prism |
| 27 | infinity | 4 | air |  |
| 28 | infinity | 0.81 | 1.55 / 60 | filter or prism |
| 29 | infinity | 1.6 | 1.52 / 69 | filter or prism |
| 30 | infinity | 20 | 1.58913 / 61.2 | filter or prism |
| 31 | infinity | 0.57 | 1.55 / 60 | filter or prism |
| 32 | infinity | 0.8 | 1.51633 / 64.2 | filter or prism |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.7 | mm | 0.0308 | printed | Numerical Value Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.48 | mm | 0.0499 | printed | Numerical Value Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 21.83 | mm | 0.0873 | printed | Numerical Value Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the stop the patent places two shutters, and in front of it a prism with two mirrors, which
  give the left and the right picture one after the other. The table lists only the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
