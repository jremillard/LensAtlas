# Miniature camera lens, 5 elements, 3.64 mm, f/2.25

- lens: US9482844B2/embodiment-6
- source: US9482844B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.25
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.64 mm at f/2.25, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.249 | air | stop |
| 2 | 1.406 | 0.561 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.853 | 0.045 | air | asphere |
| 4 | 10.053 | 0.232 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.672 | 0.351 | air | asphere |
| 6 | 7.328 | 0.254 | 1.639 / 23.5 | element 3, asphere |
| 7 | 6.451 | 0.406 | air | asphere |
| 8 | -5.182 | 0.641 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.063 | 0.413 | air | asphere |
| 10 | -6.743 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.349 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.7352 | 1.6435E-01 | -6.8628E-02 | 1.8637E-01 | -6.4475E-01 | 1.0983E+00 | -7.4882E-01 | 0 |
| 3 | 64.118 | -3.3384E-01 | 1.0205E+00 | -1.4433E+00 | 3.259E-01 | 6.4899E-01 | -4.9626E-01 | 0 |
| 4 | 31.545 | -4.4848E-01 | 1.6382E+00 | -2.7616E+00 | 2.0374E+00 | -5.9971E-01 | 0 | 0 |
| 5 | -9.2753 | -1.3656E-01 | 7.8294E-01 | -1.1927E+00 | 8.7824E-01 | -1.8173E-01 | 0 | 0 |
| 6 | -61.566 | -3.3842E-01 | 2.8456E-01 | -5.9328E-01 | 8.5305E-01 | -3.9849E-01 | 0 | 0 |
| 7 | 6.0243 | -2.7236E-01 | 1.6646E-01 | -2.3628E-01 | 2.4234E-01 | -4.4512E-02 | 0 | 0 |
| 8 | 5.7154 | 5.258E-03 | 2.3669E-02 | -4.9586E-02 | 3.0517E-02 | -6.4053E-03 | 1.685E-04 | 0 |
| 9 | -2.4004 | 6.2074E-02 | -1.0718E-01 | 1.5304E-01 | -9.1117E-02 | 2.4502E-02 | -2.4199E-03 | -5.286E-05 |
| 10 | 7.6945 | -1.1037E-01 | 5.7341E-02 | -1.1523E-02 | 1.345E-03 | -1.1138E-04 | 6.4399E-06 | 0 |
| 11 | -8.5802 | -1.1139E-01 | 6.0225E-02 | -2.5976E-02 | 7.5258E-03 | -1.3864E-03 | 1.4538E-04 | -6.4852E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.77 | mm | 0.0462 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -95.02 | mm | 0.76 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.0786). The patent means something else, or the number was misread.
