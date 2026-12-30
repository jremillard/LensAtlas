# Miniature camera lens, 6 elements, 4.326 mm, f/1.82

- lens: US10598898B2/embodiment-1
- source: US10598898B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.326
- f_number: 1.82
- half_field_deg: 37.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co. Ltd. from the patent "Camera
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 4.326 mm at f/1.82, with a
half field of 37.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.65682 | 0.598 | 1.5441 / 56.04 | element 1, asphere |
| 2 | 4.44584 | 0.056 | air | asphere |
| 3 | 4.27155 | 0.233 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 2.36212 | 0.257 | air | asphere |
| 5 | 2.92027 | 0.441 | 1.5441 / 56.04 | element 3, asphere |
| 6 | 7.14159 | 0.448 | air | asphere |
| 7 | 5.75237 | 0.325 | 1.6398 / 23.27 | element 4, asphere |
| 8 | 4.83575 | 0.393 | air | asphere |
| 9 | 6.19213 | 0.564 | 1.5441 / 56.04 | element 5, asphere |
| 10 | -4.28608 | 0.243 | air | asphere |
| 11 | 10.14013 | 0.343 | 1.5441 / 56.04 | element 6, asphere |
| 12 | 1.41653 | 0.35 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.000073096 | -7.7522E-03 | 2.7173E-02 | -7.7363E-02 | 9.4978E-02 | -6.6391E-02 | 1.9259E-02 | -2.2869E-03 | 0 | 0 |
| 2 | -0.0050661 | -1.1602E-01 | 2.7521E-01 | -4.0231E-01 | 2.9095E-01 | -9.5822E-02 | 4.3789E-03 | 2.4737E-03 | 0 | 0 |
| 3 | 0.0069197 | -1.7435E-01 | 4.2348E-01 | -5.567E-01 | 3.9319E-01 | -9.9777E-02 | -1.2918E-02 | 6.5498E-03 | 0 | 0 |
| 4 | -0.0025853 | -1.2075E-01 | 3.2093E-01 | -4.5563E-01 | 4.4034E-01 | -2.5242E-01 | 1.1049E-01 | -2.967E-02 | 0 | 0 |
| 5 | 0.0022078 | -6.4554E-02 | 3.961E-02 | 3.2971E-02 | -2.8316E-01 | 4.5553E-01 | -3.2601E-01 | 9.1477E-02 | 0 | 0 |
| 6 | 0.075761 | -5.5738E-02 | 2.6956E-03 | 8.4503E-02 | -3.2345E-01 | 4.1873E-01 | -2.6132E-01 | 6.482E-02 | 0 | 0 |
| 7 | 0.046944 | -1.4435E-01 | 1.053E-02 | 1.558E-01 | -3.5343E-01 | 3.3416E-01 | -1.6446E-01 | 3.2921E-02 | 0 | 0 |
| 8 | -0.013192 | -1.6949E-01 | 7.7943E-02 | -3.9263E-02 | 1.1546E-02 | -7.8459E-03 | 5.9477E-03 | -1.22E-03 | 0 | 0 |
| 9 | 0.077019 | -7.4645E-03 | -4.2344E-02 | -9.4285E-03 | 2.6541E-02 | -2.2889E-02 | 6.6625E-03 | 4.3017E-04 | -3.9591E-04 | 3.2912E-05 |
| 10 | -44.699 | 5.4031E-02 | -4.3121E-02 | 2.646E-02 | -2.1739E-02 | 1.0859E-02 | -3.067E-03 | 5.1467E-04 | -4.9432E-05 | 2.1071E-06 |
| 11 | 0.1112 | -3.0539E-01 | 1.9838E-01 | -7.7608E-02 | 2.168E-02 | -4.5053E-03 | 7.1938E-04 | -8.7641E-05 | 7.1646E-06 | -2.7854E-07 |
| 12 | -8.1878 | -1.4997E-01 | 8.4696E-02 | -3.3079E-02 | 7.5243E-03 | -7.9053E-04 | -1.776E-05 | 1.3218E-05 | -1.2153E-06 | 3.6877E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.326 | mm | 0.0173 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected: A14 of surface 11.** The text prints -7.1938E-04. Embodiments 2 and 3 print
  7.1941E-04 and 7.1936E-04. With the plus sign the rays of the whole field meet within about 6
  micrometres, with the minus sign they miss by up to 0.4 mm.
