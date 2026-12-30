# Miniature camera lens, 6 elements

- lens: US11550131B2/example-4
- source: US11550131B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging apparatus and
electronic device". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 4.757 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4184 | air | 0 in the patent, stop |
| 2 | 2.4375 | 0.7092 | 1.57 / 61.8 | 1 in the patent, element 1, asphere |
| 3 | 3.8713 | 0.2103 | air | 2 in the patent, asphere |
| 4 | 4.002 | 0.6365 | 1.54 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -22.2421 | 0.033 | air | 4 in the patent, asphere |
| 6 | 8.1544 | 0.253 | 1.67 / 19.4 | 5 in the patent, element 3, asphere |
| 7 | 3.4149 | 0.553 | air | 6 in the patent, asphere |
| 8 | -48.7489 | 0.6963 | 1.73 / 38.9 | 7 in the patent, element 4, asphere |
| 9 | -52.9433 | 0.3369 | air | 8 in the patent, asphere |
| 10 | 2.3729 | 0.5665 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 3.5264 | 0.4163 | air | 10 in the patent, asphere |
| 12 | 2.0783 | 0.5485 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.3744 | 0.4035 | air | 12 in the patent, asphere |
| 14 | infinity | 0.121 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.621 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.0337 | 8.0647E-02 | -6.286E-02 | 3.7813E-02 | -1.671E-02 | 3.7472E-03 | -3.0845E-04 | 0 |
| 3 | -10.0974 | -2.537E-02 | -1.229E-02 | -8.8443E-05 | 4.851E-03 | -1.9732E-03 | 2.875E-04 | 0 |
| 4 | -24.1958 | 3.362E-03 | -3.3E-02 | 6.632E-03 | 9.794E-03 | -4.816E-03 | 6.2339E-04 | 0 |
| 5 | -68.0044 | 2.3566E-02 | -9.23E-02 | 7.6472E-02 | -3.381E-02 | 7.6956E-03 | -7.1581E-04 | 0 |
| 6 | -60.0921 | 1.984E-02 | -6.996E-02 | 5.0024E-02 | -2.193E-02 | 6.5258E-03 | -8.0972E-04 | 0 |
| 7 | -6.292 | -4.59E-03 | 1.1107E-02 | -2.5961E-02 | 2.1106E-02 | -7.388E-03 | 1.2471E-03 | 0 |
| 8 | -27.2177 | -3.352E-02 | 1.9847E-02 | -2.4186E-02 | 1.9524E-02 | -1.1149E-02 | 3.4337E-03 | -4E-04 |
| 9 | 8 | -7.761E-02 | 3.0816E-02 | -1.5553E-02 | 7.069E-03 | -2.493E-03 | 5.2021E-04 | -4E-05 |
| 10 | 0 | -9.005E-02 | 3.804E-03 | 1.495E-02 | -4.767E-02 | 4.6048E-02 | -2.365E-02 | 6.683E-03 |
| 11 | 0 | -8.213E-02 | 1.0099E-01 | -1.1885E-01 | 7.6254E-02 | -3.0789E-02 | 7.937E-03 | -1.25E-03 |
| 12 | -0.6531 | -3.9885E-01 | 2.0695E-01 | -9.423E-02 | 3.7231E-02 | -1.0412E-02 | 1.868E-03 | -2E-04 |
| 13 | -3.7621 | -1.8273E-01 | 1.0102E-01 | -4.186E-02 | 1.2003E-02 | -2.2094E-03 | 2.49E-04 | -1.6E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -9.6E-04 |
| 11 | 1.09E-04 |
| 12 | 1.23E-05 |
| 13 | 5.15E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface with power |  | 4.73 | mm | 0.0189 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.12895). The
  patent means something else, or the number was misread.
- Focal length: 4.757 mm follows from the table.
