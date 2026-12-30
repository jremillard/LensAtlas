# Zoom lens, 12 elements, 7.71 to 21.83 mm, f/2 to 4.5

- lens: US6414791B1/embodiment-3
- source: US6414791B1
- example: Numerical Value Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.71 to 21.83
- f_number: 2 to 4.5
- half_field_deg: 10.65 to 3.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for photographing a
stereoscopic image, zoom lens and image pickup optical system". It has 12 elements with spherical
surfaces only. The focal length is 7.71 to 21.83 mm at f/2 to 4.5, with a half field of 10.65 to 3.9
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

| position | focal length | F-number | half field (deg) | d8 | d14 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 7.71 | 2 | 10.65 | 39.95 | 1.5 | 2.78 | 2.015404 |
| 2 | 12.51 | not given | not given | 18.87 | 12.9 | 12.46 | 2.011997 |
| 3 | 21.83 | 4.5 | 3.9 | 2.97 | 7.29 | 33.97 | 2.01623 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.9 | 1.86 | 1.80518 / 25.4 | element 1 |
| 2 | -23.431 | 0.19 | air |  |
| 3 | -54.19 | 0.6 | 1.883 / 40.8 | element 2 |
| 4 | 10.661 | 20.03 | air |  |
| 5 | infinity | 6.69 | air | stop |
| 6 | -15.979 | 2.24 | 1.834 / 37.2 | element 3 |
| 7 | -11.756 | 0.8 | 1.48749 / 70.2 | element 4 |
| 8 | -25.517 | d8 | air |  |
| 9 | -17.236 | 1.4 | 1.60342 / 38 | element 5 |
| 10 | -20.264 | 0.13 | air |  |
| 11 | -166.704 | 3.82 | 1.497 / 81.5 | element 6 |
| 12 | -36.269 | 0.16 | air |  |
| 13 | 149.167 | 3.48 | 1.497 / 81.5 | element 7 |
| 14 | -95.752 | d14 | air |  |
| 15 | 20.581 | 9.91 | 1.497 / 81.5 | element 8 |
| 16 | -99.859 | 2.13 | air |  |
| 17 | -95.956 | 1.5 | 1.7725 / 49.6 | element 9 |
| 18 | 216.409 | 2.67 | air |  |
| 19 | 73.146 | 1.3 | 1.834 / 37.2 | element 10 |
| 20 | 11.75 | 9.2 | 1.60311 / 60.6 | element 11 |
| 21 | -22.614 | 0.46 | air |  |
| 22 | -18.667 | 1 | 1.7859 / 44.2 | element 12 |
| 23 | -58.545 | d23 | air |  |
| 24 | infinity | 1.6 | 1.51633 / 64.1 | filter or prism |
| 25 | infinity | 4 | air |  |
| 26 | infinity | 0.81 | 1.55 / 60 | filter or prism |
| 27 | infinity | 1.6 | 1.52 / 69 | filter or prism |
| 28 | infinity | 20 | 1.58913 / 61.2 | filter or prism |
| 29 | infinity | 0.57 | 1.55 / 60 | filter or prism |
| 30 | infinity | 0.8 | 1.51633 / 64.2 | filter or prism |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.71 | mm | 0.0308 | printed | Numerical Value Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.51 | mm | 0.05 | printed | Numerical Value Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 21.83 | mm | 0.0873 | printed | Numerical Value Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the stop the patent places two shutters, and in front of it a prism with two mirrors, which
  give the left and the right picture one after the other. The table lists only the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
