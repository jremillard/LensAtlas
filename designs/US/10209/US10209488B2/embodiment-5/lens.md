# Wide-angle lens, 5 elements, 2.25 mm, f/2.35

- lens: US10209488B2/embodiment-5
- source: US10209488B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.25
- f_number: 2.35
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.25 mm at f/2.35, with a half field of 67 degrees.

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
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.239 | 0.348 | 1.545 / 56 | element 1, asphere |
| 2 | -43.683 | 0.929 | air | asphere |
| 3 | infinity | -0.034 | air | stop |
| 4 | 2.895 | 0.919 | 1.544 / 56 | element 2, asphere |
| 5 | -1.59 | 0.029 | air | asphere |
| 6 | 5.073 | 0.21 | 1.65 / 21.8 | element 3, asphere |
| 7 | 2.181 | 0.524 | air | asphere |
| 8 | -2.695 | 0.796 | 1.544 / 56 | element 4, asphere |
| 9 | -0.947 | 0.237 | air | asphere |
| 10 | 2.263 | 0.522 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.839 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.15125 | 2.5335E-01 | -1.26E-01 | 4.0147E-02 | 2.5732E-03 | -5.2481E-03 | 8.6318E-04 | 0 |
| 2 | 90 | 2.4055E-01 | 2.7892E-01 | -8.37E-01 | 1.0575E+00 | -5.4393E-01 | 8.5675E-02 | 0 |
| 4 | -44.484 | 2.2938E-01 | -5.2003E-01 | 8.4359E-01 | -1.1344E+00 | 5.8003E-01 | 0 | 0 |
| 5 | -0.57801 | 5.8551E-02 | -6.8621E-01 | 1.8592E+00 | -2.459E+00 | 1.1016E+00 | 0 | 0 |
| 6 | 4.3154 | -1.4821E-01 | -4.4419E-01 | 1.1379E+00 | -1.2571E+00 | 4.7532E-01 | -7.8179E-03 | 0 |
| 7 | -1.2291 | -1.6584E-01 | 6.046E-03 | 1.696E-01 | -2.2322E-01 | 1.2797E-01 | -2.811E-02 | 0 |
| 8 | 0.82788 | 6.0835E-02 | -2.7916E-01 | 7.5913E-01 | -8.703E-01 | 5.3777E-01 | -1.7674E-01 | 2.3847E-02 |
| 9 | -1.2595 | 3.2861E-02 | 2.8054E-02 | -1.5776E-01 | 2.4705E-01 | -1.4338E-01 | 3.6013E-02 | -3.3528E-03 |
| 10 | -84.187 | -8.8709E-02 | 9.9902E-03 | 2.4106E-02 | -2.3871E-02 | 9.1966E-03 | -1.5726E-03 | 9.944E-05 |
| 11 | -6.2788 | -5.9586E-02 | 2.5669E-02 | -8.9247E-03 | 2.0157E-03 | -2.7395E-04 | 1.9993E-05 | -5.9794E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.25 | mm | 0.009 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.44 | mm | 0.0515 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.03 | mm | 0.0162 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.06 | mm | 0.0485 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
