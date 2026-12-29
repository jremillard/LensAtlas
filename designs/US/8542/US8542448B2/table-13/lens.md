# Miniature camera lens, 5 elements, 3.54 mm, f/2.1

- lens: US8542448B2/table-13
- source: US8542448B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.1
- half_field_deg: 37.959
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.54 mm
at f/2.1.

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
- Half field: 37.959 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 2.2433 | 0.5733 | 1.53339 / 55.9 | element 1, asphere |
| 3 | -7.8455 | 0.1 | air | asphere |
| 4 | 6.975 | 0.4 | 1.63351 / 23.6 | element 2, asphere |
| 5 | 2.0147 | 0.3087 | air | asphere |
| 6 | 3.6294 | 0.5681 | 1.53339 / 55.9 | element 3, asphere |
| 7 | 7.5787 | 0.469 | air | asphere |
| 8 | -7.3637 | 0.7167 | 1.53339 / 55.9 | element 4, asphere |
| 9 | -1.094 | 0.1109 | air | asphere |
| 10 | 1.6311 | 0.4198 | 1.53339 / 55.9 | element 5, asphere |
| 11 | 0.6189 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.3715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.7720806 | -2.3641036E-02 | 1.4927621E-01 | -7.1565859E-01 | 9.7207144E-01 | 4.5904606E-01 | -3.0316677E+00 | 3.2852896E+00 |
| 3 | 0 | 3.8913017E-02 | -4.5595655E-01 | 1.1419873E+00 | -1.9154282E+00 | 2.6152276E+00 | -2.8005733E+00 | 1.7545604E+00 |
| 4 | 0 | 4.4296473E-02 | -5.2458376E-01 | 1.197106E+00 | -2.0649909E+00 | 3.613297E+00 | -4.4626526E+00 | 2.8861074E+00 |
| 5 | 0.38480009 | 4.020277E-02 | -4.2499942E-01 | 6.7157497E-01 | -6.283608E-01 | 7.4673518E-01 | -8.4665884E-01 | 4.9925851E-01 |
| 6 | -15.620956 | -1.5894263E-02 | 3.8324462E-02 | -4.1306671E-01 | 4.6850231E-01 | 4.2660122E-01 | -1.2739197E+00 | 9.8846714E-01 |
| 7 | -339.84115 | -2.3087158E-02 | 2.2612397E-01 | -5.9195364E-01 | 3.5490601E-01 | 3.1274643E-01 | -5.5475594E-01 | 2.8001305E-01 |
| 8 | 16.520887 | -5.5681968E-02 | 4.0291092E-01 | -7.1740409E-01 | 3.9019588E-01 | 1.0322945E-01 | -2.6283585E-01 | 1.5669014E-01 |
| 9 | -10.820266 | -3.4179795E-01 | 2.7834548E-01 | -3.2233374E-02 | -1.1294774E-01 | -1.0452332E-02 | 7.2809392E-02 | -1.7222877E-02 |
| 10 | -6.9008151 | -2.0822981E-01 | -8.5522366E-02 | 1.047529E-01 | -1.8970985E-02 | 1.1246068E-02 | -1.1320593E-02 | 3.7444503E-03 |
| 11 | -3.9667786 | 2.71294E-02 | -2.9596668E-01 | 2.6495454E-01 | -4.6424645E-02 | -6.5214631E-02 | 4.6010466E-02 | -1.2111947E-02 |

| surface | A10 |
|---|---|
| 2 | -1.2135927E+00 |
| 3 | -4.6503584E-01 |
| 4 | -7.2135948E-01 |
| 5 | -1.0874836E-01 |
| 6 | -2.6676943E-01 |
| 7 | -4.8078653E-02 |
| 8 | -3.8489935E-02 |
| 9 | -2.3783424E-03 |
| 10 | -4.115216E-04 |
| 11 | 1.1869086E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.44 | mm | 0.0995 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
