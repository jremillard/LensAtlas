# Miniature camera lens, 8 elements, 3.81 mm, f/1.57

- lens: US10571661B2/embodiment-8
- source: US10571661B2
- example: Embodiment 8, TABLE-US-00035 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 1.57
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 3.81 mm at f/1.57, with a half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.92 | 0.182 | 1.669 / 19.5 | element 1, asphere |
| 2 | 1.765 | 0.03 | air | asphere |
| 3 | 1.857 | 0.573 | 1.545 / 56 | element 2, asphere |
| 4 | 4.432 | 0.037 | air | asphere |
| 5 | infinity | 0.003 | air | stop |
| 6 | 3.264 | 0.23 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.497 | 0.184 | air | asphere |
| 8 | 2.42 | 0.437 | 1.544 / 56 | element 4, asphere |
| 9 | 7.865 | -0.04 | air | asphere |
| 10 | infinity | 0.359 | air |  |
| 11 | -18.28 | 0.317 | 1.669 / 19.5 | element 5, asphere |
| 12 | 9.931 | 0.119 | air | asphere |
| 13 | -4.234 | 0.45 | 1.544 / 56 | element 6, asphere |
| 14 | -1.543 | 0.025 | air | asphere |
| 15 | 12.076 | 0.387 | 1.669 / 19.5 | element 7, asphere |
| 16 | -140.349 | 0.278 | air | asphere |
| 17 | 2.433 | 0.312 | 1.544 / 56 | element 8, asphere |
| 18 | 1.005 | 0.4 | air | asphere |
| 19 | infinity | 0.21 | 1.544 / 56 |  |
| 20 | infinity | 0.562 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.43103 | -1.5135E-02 | 2.3019E-02 | -5.3485E-02 | 4.7621E-02 | -2.3235E-02 | 4.009E-03 | 0 |
| 2 | -0.27695 | -5.5586E-03 | -2.7074E-02 | 2.9887E-03 | 3.8215E-03 | -2.9578E-03 | 0 | 0 |
| 3 | -0.38667 | 1.01E-02 | -4.6149E-02 | 3.9482E-02 | -2.8954E-02 | 8.113E-03 | 0 | 0 |
| 4 | -3.9922 | -5.8373E-02 | -6.8163E-02 | 8.4238E-02 | -4.4092E-02 | 1.037E-02 | 0 | 0 |
| 6 | -37.464 | 1.2402E-02 | -2.0369E-01 | 3.6361E-01 | -3.2601E-01 | 1.6581E-01 | -3.5221E-02 | 0 |
| 7 | -18.452 | 4.5875E-03 | -7.731E-02 | 7.4956E-02 | 3.6871E-02 | -8.9116E-02 | 3.9998E-02 | 0 |
| 8 | -16.655 | 5.9142E-02 | -1.5637E-01 | 1.2277E-01 | -9.9744E-02 | 3.2886E-02 | 3.991E-03 | 0 |
| 9 | -6.8319 | -2.4568E-02 | -6.4073E-02 | 7.0349E-03 | -2.7123E-02 | 2.2785E-02 | -5.5447E-03 | 0 |
| 11 | 90 | -2.6154E-01 | 3.881E-01 | -9.6169E-01 | 1.2886E+00 | -8.7024E-01 | 2.6495E-01 | -2.3335E-02 |
| 12 | 54.464 | -3.4711E-01 | 9.4391E-01 | -2.0257E+00 | 2.2809E+00 | -1.3711E+00 | 4.1305E-01 | -4.8437E-02 |
| 13 | 8.8723 | -2.0588E-01 | 1.3092E+00 | -2.704E+00 | 2.8482E+00 | -1.6385E+00 | 4.8642E-01 | -5.8327E-02 |
| 14 | -1.1897 | 1.4705E-01 | -2.6104E-01 | 3.3022E-01 | -2.6879E-01 | 1.2969E-01 | -3.2261E-02 | 3.1158E-03 |
| 15 | 3.0182 | 2.3205E-01 | -6.2269E-01 | 7.3081E-01 | -5.9375E-01 | 3.2198E-01 | -1.1327E-01 | 2.3364E-02 |
| 16 | -2.3943 | 9.0345E-02 | -2.0024E-01 | 1.477E-01 | -7.0409E-02 | 2.054E-02 | -3.1943E-03 | 2.0101E-04 |
| 17 | -22.655 | -4.9378E-01 | 4.5553E-01 | -3.0082E-01 | 1.3859E-01 | -4.0662E-02 | 7.0126E-03 | -6.1286E-04 |
| 18 | -6.0624 | -2.6178E-01 | 2.3749E-01 | -1.4793E-01 | 6.2715E-02 | -1.7982E-02 | 3.3976E-03 | -4.0235E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | -2.094E-03 | 0 |
| 16 | 0 | 0 |
| 17 | 1.4712E-05 | 7.3927E-07 |
| 18 | 2.6832E-05 | -7.6057E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00035 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -62.02 | mm | 0.496 | printed | TABLE-US-00035 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.44 | mm | 0.0435 | printed | TABLE-US-00035 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.06 | mm | 0.144 | printed | TABLE-US-00035 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.25 | mm | 0.05 | printed | TABLE-US-00035 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.58 | mm | 0.0766 | printed | TABLE-US-00035 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00035 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.64 | mm | 0.133 | printed | TABLE-US-00035 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.41 | mm | 0.0273 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
