# Miniature camera lens, 4 elements, 3.95 mm, f/2.5

- lens: US9667847B2/embodiment-2
- source: US9667847B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.5
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.95 mm at f/2.5, with a half field of 17.2 degrees.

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
- Half field: 17.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.149 | air | stop |
| 2 | 1.142 | 0.701 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.727 | 0.05 | air | asphere |
| 4 | 3.342 | 0.313 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.205 | 0.425 | air | asphere |
| 6 | -3.878 | 1.089 | 1.639 / 23.5 | element 3, asphere |
| 7 | -4.511 | 0.139 | air | asphere |
| 8 | -3.238 | 0.839 | 1.583 / 30.2 | element 4, asphere |
| 9 | -68.759 | 0.25 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.4295 | 1.9019E-01 | -1.6829E-02 | -1.106E-01 | 2.0033E-01 | 1.0399E-02 | -3.0274E-01 |
| 3 | 22.251 | -4.7225E-03 | 2.5016E-02 | 1.6666E-01 | -8.0387E-01 | 4.2018E-01 | 3.6657E-02 |
| 4 | -25.19 | -4.2018E-02 | -3.76E-03 | 1.3782E+00 | -4.8732E+00 | 6.975E+00 | -4.3913E+00 |
| 5 | -0.31796 | -6.8729E-02 | 2.4235E-01 | 1.9957E+00 | -7.7718E+00 | 2.1443E+01 | -2.2285E+01 |
| 6 | 1.7727 | -1.0438E-01 | -2.5642E-01 | 2.0929E+00 | -9.899E+00 | 2.4639E+01 | -2.4691E+01 |
| 7 | 21.06 | 1.2414E-01 | -2.105E-01 | 8.5779E-01 | -1.1464E+00 | 1.0898E+00 | -5.474E-01 |
| 8 | -30.25 | -4.2198E-02 | -2.9854E-01 | 1.2212E+00 | -1.8241E+00 | 1.6359E+00 | -6.8817E-01 |
| 9 | -50 | -6.7034E-03 | -2.2588E-01 | 3.7626E-01 | -3.4953E-01 | 1.7082E-01 | -3.4359E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.13 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -131.85 | mm | 1.05 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 0.76 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.631419). The patent means something else, or the number was misread.
