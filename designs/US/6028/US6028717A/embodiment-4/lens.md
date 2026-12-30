# Zoom lens, 6 elements, 3.4 to 19.3 mm, f/4.1 to 5.8

- lens: US6028717A/embodiment-4
- source: US6028717A
- example: TABLE 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 19.3
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 3.4 to 19.3 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 4.1 | 0.8 | 6.888 | 1.568 | 1.163 | 1.918375 |
| 2 | 8 | 4.9 | 4.984 | 2.285 | 2.341 | 2.91 | 1.916154 |
| 3 | 19.3 | 5.8 | 10.083 | 0.9 | 1.3 | 2.335 | 1.917708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.632 | 0.55 | 1.8335 / 21 | element 1 |
| 2 | 7.201 | 0.892 | air |  |
| 3 | 7.857 | 1.937 | 1.7725 / 49.77 | element 2 |
| 4 | 77.655 | d4 | air |  |
| 5 | 153.589 | 0.6 | 1.7725 / 49.77 | element 3 |
| 6 | 2.19 | 1.147 | air |  |
| 7 | 7.51 | 0.916 | 1.8335 / 21 | element 4, asphere |
| 8 | 18.393 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 2.353 | 1.73 | 1.48749 / 70.44 | element 5 |
| 11 | -10.915 | 0.673 | air |  |
| 12 | 15.29 | 0.615 | 1.8335 / 21 | element 6, asphere |
| 13 | 4.896 | d13 | air | asphere |
| 14 | infinity | 4.2 | 1.5168 / 64.2 | filter and cover glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.4004E-03 | -1.1554E-03 | 8.3042E-04 | 6.2446E-05 | -2.0248E-05 |
| 8 | 0 | -3.0186E-03 | -7.1783E-04 | 5.7385E-04 | 1.1743E-04 | -2.4479E-05 |
| 12 | 0 | -4.1599E-02 | -4.0957E-03 | -2.8086E-04 | 2.6307E-05 | -1.0389E-04 |
| 13 | 0 | -3.2188E-02 | 1.2557E-04 | 1.3471E-03 | -1.7388E-05 | -2.5972E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.0136 | printed | TABLE 4 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.032 | printed | TABLE 4 in text.md |
| f_3 | focal length | position 3 | 19.3 | mm | 0.0772 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radius of surface 11 are missing in the text of the patent. They were found
  by trying all combinations of signs: only this one gives the printed focal lengths at all three
  positions and leaves the picture in the same place (within 0.012 mm) while zooming.
- Signs or powers of ten of some aspheric terms are misprinted: A6 of surface 12: printed 0.0040957,
  used -0.0040957. With them the light on the axis comes together at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
