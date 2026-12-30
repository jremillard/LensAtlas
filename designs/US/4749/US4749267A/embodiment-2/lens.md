# Zoom lens, 12 elements, 14 to 42 mm, f/2

- lens: US4749267A/embodiment-2
- source: US4749267A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio zoom lens system". It
has 12 elements and 2 aspheric surfaces. The focal length is 14 to 42 mm at f/2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d12 | d23 |
|---|---|---|---|---|---|---|
| 1 | 14 | 2 | 0.6002 | 12.7187 | 6.4669 | 23.29995 |
| 2 | 24.25 | 2 | 8.872 | 3.467 | 7.446 | 23.30019 |
| 3 | 42 | 2 | 14.853 | 4.077 | 0.856 | 23.30025 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.0712 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 29.758 | 8 | 1.62374 / 47.1 | element 2 |
| 3 | -163.7286 | 0.17 | air |  |
| 4 | 26.071 | 6 | 1.49109 / 57 | element 3, asphere |
| 5 | 191.4729 | d5 | air |  |
| 6 | 29.233 | 1.04 | 1.72916 / 54.68 | element 4 |
| 7 | 11.6601 | 3.95 | air |  |
| 8 | -20.4964 | 1.04 | 1.6968 / 55.52 | element 5 |
| 9 | 16.423 | 3.1 | 1.84666 / 23.88 | element 6 |
| 10 | 174.3451 | d10 | air |  |
| 11 | -16.6009 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -25.4742 | d12 | air |  |
| 13 | 104.7398 | 2.6726 | 1.762 / 40.1 | element 8 |
| 14 | -45.1397 | 0.6433 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 19.414 | 4.6702 | 1.6968 / 55.52 | element 9 |
| 17 | -61.1447 | 3.2247 | air |  |
| 18 | -19.2492 | 1.4025 | 1.84666 / 23.88 | element 10, asphere |
| 19 | 19.4429 | 5.8839 | air |  |
| 20 | 334.8746 | 3.9217 | 1.56873 / 63.16 | element 11 |
| 21 | -15.6686 | 0.1342 | air |  |
| 22 | 29.9458 | 3.901 | 1.56873 / 63.16 | element 12 |
| 23 | -56.2051 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.0399E-07 | -2.614E-10 | -4.9659E-13 | 0 |
| 18 | 0 | -1.0649E-05 | 4.649E-08 | 7.5166E-10 | 5E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives field angles of 15 to 45 degrees for the lens, half fields of about 22.5 to 7.5
  degrees. No number is printed for the single examples.
- The index of element 3 is printed as "n_14"; it is n_3.
- The patent prints no focal length for the middle position. The table gives 24.25 mm.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
