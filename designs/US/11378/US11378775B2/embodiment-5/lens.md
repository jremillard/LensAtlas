# Camera lens, 5 elements, 16.432 mm, f/2.5

- lens: US11378775B2/embodiment-5
- source: US11378775B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.432
- f_number: 2.5
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera lens". It has 5 elements and
ten aspheric surfaces. The focal length is 16.432 mm at f/2.5, with a half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1007 | 4.195 | 1.5439 / 55.95 | element 1, asphere |
| 2 | -33.8926 | 1.398 | air | asphere |
| 3 | -3.6264 | 0.449 | 1.6606 / 20.40 | element 2, asphere |
| 4 | -22.9725 | 0.167 | air | asphere |
| 5 | infinity | 0.328 | air | stop |
| 6 | 26.8288 | 0.803 | 1.6606 / 20.40 | element 3, asphere |
| 7 | -205.5056 | 0.08 | air | asphere |
| 8 | -15.0717 | 0.573 | 1.6150 / 25.92 | element 4, asphere |
| 9 | -9.2912 | 0.05 | air | asphere |
| 10 | 4.8621 | 2.177 | 1.5439 / 55.95 | element 5, asphere |
| 11 | 5.3424 | 0.5 | air | asphere |
| 12 | infinity | 6 | 1.7725 / 49.60 | plate |
| 13 | infinity | 2.345 | air |  |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | plate |
| 15 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.1257E-05 | 1.534E-07 | 6.5263E-08 | 0 | 0 | 0 |
| 2 | 0 | 2.0735E-03 | -5.2894E-05 | -1.6288E-06 | 0 | 0 | 0 |
| 3 | -16.926 | 5.9618E-03 | -3.2002E-03 | 8.0629E-04 | -1.1644E-04 | 6.8799E-06 | 0 |
| 4 | 0 | 5.538E-02 | -2.7003E-02 | 7.2189E-03 | -1.2148E-03 | 1.1496E-04 | -4.42E-06 |
| 6 | 0 | 3.0028E-02 | -6.6986E-03 | -5.268E-03 | 2.3254E-03 | -3.3998E-04 | 1.7868E-05 |
| 7 | 0 | -9.4896E-02 | 9.0683E-02 | -4.4054E-02 | 1.1527E-02 | -1.5305E-03 | 8.2136E-05 |
| 8 | 0 | -1.3929E-01 | 1.3906E-01 | -6.1912E-02 | 1.5302E-02 | -2.0008E-03 | 1.0726E-04 |
| 9 | -18.021 | -2.1278E-02 | 4.045E-02 | -2.16E-02 | 5.7E-03 | -7.7619E-04 | 4.3111E-05 |
| 10 | 2.3095 | -7.6939E-03 | 4.3371E-03 | -6.0627E-03 | 2.2438E-03 | -3.7462E-04 | 2.4178E-05 |
| 11 | 3.7177 | -9.6949E-03 | -1.2892E-03 | 4.6252E-04 | -1.1278E-04 | 1.3143E-05 | -8.9383E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.432 | mm | 0.0657 | printed | tables of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.05 | mm | 0.02 | printed | tables of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 9.87 | mm | 0.079 | printed | tables of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.58 | mm | 0.0526 | printed | tables of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 35.739 | mm | 0.286 | printed | tables of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 37.959 | mm | 0.304 | printed | tables of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | 38.295 | mm | 0.306 | printed | tables of Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 9 deg | 2.619 | mm | 0.0524 | printed | tables of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length 16.432 mm and 35.739 mm for the third lens. The table gives
  16.486 and 35.972 mm, and with it real rays focus within 2 micrometers over the whole field. So
  the two printed focal lengths are doubtful.
- The table was read by an AI from the text of the patent and traced before it was taken.
