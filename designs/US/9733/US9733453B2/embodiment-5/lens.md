# Miniature camera lens, 6 elements, 4.97 mm, f/2.2

- lens: US9733453B2/embodiment-5
- source: US9733453B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.97
- f_number: 2.2
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.97 mm at f/2.2, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.226 | 0.742 | 1.544 / 55.9 | element 1, asphere |
| 2 | -47.506 | 0.045 | air | asphere |
| 3 | infinity | 0.005 | air | stop |
| 4 | 4.06 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.03 | 0.431 | air | asphere |
| 6 | -13.781 | 0.578 | 1.544 / 55.9 | element 3, asphere |
| 7 | -13.542 | 0.207 | air | asphere |
| 8 | 3.286 | 0.566 | 1.544 / 55.9 | element 4, asphere |
| 9 | 6.296 | 0.78 | air | asphere |
| 10 | -1.178 | 0.343 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.495 | 0.05 | air | asphere |
| 12 | 1.771 | 1 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.579 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.16402 | 9.5428E-04 | -1.0219E-03 | -1.3766E-03 | -1.8517E-04 | -7.7639E-05 | -1.4092E-04 | 0 |
| 2 | -30 | -2.2801E-02 | 2.9509E-02 | -2.9179E-02 | 1.5792E-02 | -4.7484E-03 | 4.8414E-04 | 0 |
| 4 | 1.5488 | -9.2921E-02 | 4.8227E-02 | -6.8103E-03 | -1.4091E-02 | 1.7909E-02 | -6.2772E-03 | 0 |
| 5 | -4.2139 | -1.4123E-02 | 4.4715E-04 | 2.1494E-02 | -1.99E-02 | 1.0996E-02 | -4.5826E-04 | 0 |
| 6 | -0.7117 | -5.7866E-03 | -3.7558E-02 | 3.9278E-02 | -4.8715E-02 | 2.5683E-02 | 0 | 0 |
| 7 | -27.178 | -8.0415E-02 | 9.2025E-03 | -4.758E-03 | -4.0579E-04 | 2.5045E-03 | 0 | 0 |
| 8 | -0.91389 | -7.12E-02 | -4.8038E-03 | -2.0006E-03 | -2.06E-04 | 2.587E-05 | 1.187E-03 | -4.3122E-04 |
| 9 | -1 | 5.0665E-03 | -2.2094E-02 | 2.9198E-03 | 1.7775E-03 | -8.8184E-04 | 9.2243E-05 | 0 |
| 10 | -6.4643 | -3.0145E-02 | -1.2112E-02 | 1.735E-02 | -4.2115E-03 | -1.1857E-04 | 6.8234E-05 | 2.5848E-06 |
| 11 | -0.53265 | 5.6319E-02 | -1.8302E-02 | 5.6458E-03 | 1.3468E-03 | -2.0054E-04 | -1.2703E-04 | 2.1612E-05 |
| 12 | -11.635 | -7.413E-02 | 3.1626E-02 | -1.3034E-02 | 3.7959E-03 | -6.7686E-04 | 6.7579E-05 | -2.9429E-06 |
| 13 | -5.2026 | -3.6333E-02 | 1.1204E-02 | -2.9103E-03 | 4.9163E-04 | -5.2524E-05 | 3.1855E-06 | -8.3228E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.97 | mm | 0.0199 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.93 | mm | 0.0314 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 773.5 | mm | 6.19 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.85 | mm | 0.0948 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.47 | mm | 0.132 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 33.41 | mm | 0.267 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
