# Camera lens, 6 elements, 4.69 mm

- lens: US9453988B2/example-13
- source: US9453988B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 1.6
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 4.69 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.0052 | 0.9 | 1.58913 / 61.1 | element 1 |
| 2 | 3.5922 | 2.27409 | air |  |
| 3 | 8.0363 | 3.85 | 1.83481 / 42.7 | element 2 |
| 4 | -7.3552 | -0.1 | air |  |
| 5 | infinity | 1.31179 | air | stop |
| 6 | -732.6867 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 3.419 | 0.6 | air | asphere |
| 8 | 11.0368 | 1.94421 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -4.6112 | 0.18 | air | asphere |
| 10 | 6.3978 | 2.35 | 1.53114 / 55.4 | element 5, asphere |
| 11 | -16.0027 | 0.7 | air | asphere |
| 12 | -8.9468 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.95348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.5400572E-02 | -5.6085666E-02 | 1.6207147E-02 | 3.074071E-03 | -2.2465912E-03 | 3.1729655E-04 | 0 |
| 7 | -1 | 4.2760434E-03 | -3.5861708E-02 | -4.1717543E-03 | 1.5729546E-02 | -6.1925687E-03 | 6.8377284E-04 | 7.7273291E-05 |
| 8 | 0 | 0 | 3.0081458E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 6.1762046E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 1.3367745E-03 | 7.8618033E-04 | 4.0502635E-03 | -2.665029E-03 | 7.2962556E-04 | -7.0745818E-05 | 0 |
| 11 | 0 | 6.0625583E-03 | -1.3742771E-02 | 1.0660019E-02 | -3.9508039E-03 | 8.6294777E-04 | -6.8442808E-05 | 0 |
| 12 | -1 | -1.5730696E-02 | 2.7415285E-02 | -2.787587E-02 | 1.4653916E-02 | 3.8805195E-03 | 4.096454E-04 | 0 |

| surface | A10 |
|---|---|
| 6 | 0 |
| 7 | -1.4400348E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 36.7 degrees are totally reflected at surface 13. A7 of surface 12
  (3.8805195E-03) probably has the wrong sign: with a minus the light gets through to the edge and
  the image is sharp. The numbers were compared with the text and stay as printed.
