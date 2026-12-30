# Miniature camera lens, 6 elements, f/1.95

- lens: US11442246B2/embodiment-2
- source: US11442246B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.856
- f_number: 1.95
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.856 mm at f/1.95, with a half field
of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.426 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.909 | 0.545 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 2.763 | 0.06 | air | asphere |
| 3 | 2.172 | 0.22 | 1.67 / 19.39 | element 2, asphere |
| 4 | 1.855 | 0.203 | air | asphere |
| 5 | 8.155 | 0.3 | 1.5444 / 55.82 | element 3, asphere |
| 6 | 7.271 | 0.06 | air | asphere |
| 7 | 1.984 | 0.56 | 1.6153 / 25.94 | element 4, asphere |
| 8 | 2.599 | 0.463 | air | asphere |
| 9 | -7.378 | 0.528 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -2.947 | 0.984 | air | asphere |
| 11 | 2.46 | 0.565 | 1.5438 / 56.03 | element 6, asphere |
| 12 | 1.425 | 0.34 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.4874 | 5.4663E-03 | 1.5103E-02 | -2.6563E-02 | 3.5039E-02 | -2.9321E-02 | 1.3405E-02 | -2.8776E-03 |
| 2 | -6.0738 | -9.2984E-02 | 3.2755E-01 | -5.3744E-01 | 5.0322E-01 | -2.7315E-01 | 7.2623E-02 | -6.5705E-03 |
| 3 | 0.26641 | -2.1627E-01 | 4.7087E-01 | -8.5542E-01 | 9.3011E-01 | -6.0636E-01 | 2.2047E-01 | -3.4508E-02 |
| 4 | 0.36582 | -1.2952E-01 | 2.6909E-01 | -5.8109E-01 | 7.5009E-01 | -6.2642E-01 | 3.0585E-01 | -6.3937E-02 |
| 5 | 34.896 | -1.9775E-02 | 2.0046E-01 | -4.4169E-01 | 5.9819E-01 | -5.0812E-01 | 2.3655E-01 | -4.5111E-02 |
| 6 | 9.8957 | -3.3744E-01 | 9.0098E-01 | -1.5996E+00 | 1.8992E+00 | -1.3568E+00 | 5.3223E-01 | -8.7805E-02 |
| 7 | -19.691 | -3.0852E-02 | 1.0635E-01 | -2.2845E-01 | 2.5754E-01 | -1.5627E-01 | 5.0169E-02 | -6.863E-03 |
| 8 | 0.38147 | -3.56E-02 | -9.5044E-03 | 7.5027E-03 | -3.5825E-03 | 1.8267E-03 | -5.9813E-04 | 6.2123E-05 |
| 9 | -49.839 | -2.2644E-02 | 8.8506E-03 | 2.5215E-02 | -1.955E-02 | 6.6121E-03 | -1.3399E-03 | 1.1983E-04 |
| 10 | -0.39693 | -5.1212E-02 | 7.9348E-02 | -7.9515E-02 | 6.3174E-02 | -2.5918E-02 | 5.0219E-03 | -3.7107E-04 |
| 11 | -9.8973 | -1.3414E-01 | 4.3841E-02 | -9.2773E-03 | 1.4547E-03 | -1.5341E-04 | 9.2989E-06 | -2.4065E-07 |
| 12 | -5.1812 | -7.2052E-02 | 2.1601E-02 | -4.7627E-03 | 6.8972E-04 | -6.2125E-05 | 3.063E-06 | -6.0975E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.712 | mm | 0.098 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 4.856 | mm | 0.049 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 4.895 mm, 0.8 % above the printed 4.856 mm.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Focal length: 4.895 mm follows from the table.
