# Miniature camera lens, 6 elements, 3.433 mm, f/1.8

- lens: US11314055B2/embodiment-1
- source: US11314055B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.433
- f_number: 1.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.433 mm at f/1.8, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.266 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.935 | 0.41 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 3.641 | 0.066 | air | asphere |
| 3 | 2.07 | 0.317 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 1.932 | 0.332 | air | asphere |
| 5 | 10.166 | 0.466 | 1.5445 / 55.99 | element 3, asphere |
| 6 | 23.334 | 0.147 | air | asphere |
| 7 | 4.014 | 0.264 | 1.6355 / 23.97 | element 4, asphere |
| 8 | 2.242 | 0.083 | air | asphere |
| 9 | 12.816 | 1.032 | 1.5445 / 55.99 | element 5, asphere |
| 10 | -1.296 | 0.5 | air | asphere |
| 11 | 3.086 | 0.449 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 0.973 | 0.555 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.168 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.87381 | -3.1116E-03 | -4.149E-04 | 3.7159E-02 | -4.9957E-02 | 3.3032E-02 | 0 | 0 |
| 2 | -22.483 | -1.967E-01 | 4.638E-01 | -5.9181E-01 | 4.5686E-01 | -1.5109E-01 | 0 | 0 |
| 3 | 1.1429 | -3.2016E-01 | 3.5717E-01 | -2.7901E-01 | -2.0101E-02 | 2.0465E-01 | -1.252E-01 | 0 |
| 4 | -0.32305 | -1.0038E-01 | 1.7628E-02 | 1.5567E-01 | -3.1104E-01 | 2.5778E-01 | -9.2324E-02 | 0 |
| 5 | 67.503 | -4.0646E-02 | -3.2498E-02 | -4.22E-02 | 5.9622E-02 | -6.7143E-02 | 0 | 0 |
| 6 | -32.383 | -1.2777E-01 | 6.9532E-02 | -6.1152E-02 | -2.0026E-01 | 3.5569E-01 | -2.4624E-01 | 6.6348E-02 |
| 7 | 7.4332 | -3.848E-01 | 2.9294E-01 | -2.4103E-01 | -1.9698E-02 | 1.4029E-01 | -4.9209E-02 | 0 |
| 8 | -11.399 | -2.4244E-01 | 2.671E-01 | -2.6359E-01 | 1.6953E-01 | -6.7845E-02 | 1.7158E-02 | -2.1593E-03 |
| 9 | -73.645 | -8.9673E-02 | 7.2231E-02 | -2.7339E-02 | -4.4408E-03 | 7.1622E-03 | -1.5479E-03 | 0 |
| 10 | -3.5524 | -1.3449E-01 | 1.1863E-01 | -1.0063E-01 | 5.8941E-02 | -1.5897E-02 | 1.6455E-03 | -2.5283E-05 |
| 11 | -63.892 | -1.7073E-01 | 8.3685E-02 | -2.8024E-02 | 6.7742E-03 | -1.0237E-03 | 8.439E-05 | -2.8991E-06 |
| 12 | -4.8623 | -7.556E-02 | 3.2469E-02 | -9.6099E-03 | 1.8289E-03 | -2.2231E-04 | 1.5493E-05 | -4.609E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.433 | mm | 0.0137 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
