# Miniature camera lens, 4 elements, 3.83 mm, f/2.12

- lens: US9667847B2/embodiment-3
- source: US9667847B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.12
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.83 mm at f/2.12, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.387 | air | stop |
| 2 | 1.193 | 0.745 | 1.514 / 56.8 | element 1, asphere |
| 3 | -5.456 | 0.078 | air | asphere |
| 4 | 3.171 | 0.27 | 1.65 / 21.5 | element 2, asphere |
| 5 | 1.095 | 0.994 | air | asphere |
| 6 | -10.422 | 0.632 | 1.65 / 21.5 | element 3, asphere |
| 7 | -2.741 | 0.237 | air | asphere |
| 8 | -1.708 | 0.28 | 1.514 / 56.8 | element 4, asphere |
| 9 | -100 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.4145 | 1.6252E-01 | 1.9596E-02 | -1.5353E-01 | 3.1381E-01 | -2.5702E-01 | 6.4895E-02 |
| 3 | -8.5216 | 1.7049E-02 | 1.9898E-01 | -6.5993E-01 | 1.1023E+00 | -1.0246E+00 | 3.8561E-01 |
| 4 | -46.303 | -8.6761E-02 | 2.5866E-01 | -4.6286E-01 | 3.9794E-01 | 9.0985E-02 | -2.5881E-01 |
| 5 | -1.8036 | -1.3472E-01 | 3.347E-01 | 1.5782E+00 | -8.2055E+00 | 1.7371E+01 | -1.2467E+01 |
| 6 | -1.2483 | -1.4866E-01 | -6.2521E-02 | -7.2059E-01 | 2.4124E+00 | -4.0077E+00 | 2.4866E+00 |
| 7 | 2.6979 | 6.3409E-02 | -2.597E-01 | -2.3611E-01 | 1.2789E+00 | -1.5191E+00 | 6.0842E-01 |
| 8 | 0.867 | 3.1216E-01 | -9.6284E-01 | 9.029E-01 | 4.8141E-01 | -1.2385E+00 | 5.2527E-01 |
| 9 | -50 | 7.6957E-02 | -6.6091E-01 | 9.4518E-01 | -6.9735E-01 | 2.553E-01 | -3.9932E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.54 | mm | 0.0443 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.39 | mm | 0.0271 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.77 | mm | 0.00708 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.61672). The patent means something else, or the number was misread.
