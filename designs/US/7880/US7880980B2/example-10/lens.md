# Miniature camera lens, 4 elements, 4.623 mm, f/2.8

- lens: US7880980B2/example-10
- source: US7880980B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.623
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Seiko Precision, Inc. from the patent "Imaging lens, and imaging device
and mobile terminal apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.623 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.055 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.28 | 0.9 | 1.49861 / 81.5 | 2 in the patent, element 1, asphere |
| 2 | -8.033 | 0.11 | air | 3 in the patent, asphere |
| 3 | 4.579 | 0.36 | 1.5906 / 30 | 4 in the patent, element 2, asphere |
| 4 | 1.958 | 0.89 | air | 5 in the patent, asphere |
| 5 | -3.703 | 0.84 | 1.52777 / 56 | 6 in the patent, element 3, asphere |
| 6 | -1.022 | 0.17 | air | 7 in the patent, asphere |
| 7 | 3.282 | 0.4 | 1.52777 / 56 | 8 in the patent, element 4, asphere |
| 8 | 0.911 | 0.6 | air | 9 in the patent, asphere |
| 9 | infinity | 0.21 | 1.51893 / 64.2 | 10 in the patent |
| 10 | infinity | 1.077 | air | 11 in the patent |
| 11 | infinity | 0.029229 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.330926094 | -2.511142E-03 | -1.4935151E-02 | 9.953244E-03 | -3.6095E-03 | 0 |
| 2 | 36.35725427 | 1.85679E-04 | -4.378826E-03 | 1.1755011E-02 | 5.977179E-03 | 0 |
| 3 | 10.10510219 | -5.0910482E-02 | -1.9933459E-02 | 6.1403348E-02 | -1.9857648E-02 | 0 |
| 4 | 1.185133522 | -5.642135E-02 | -2.1764678E-02 | 3.7214609E-02 | -1.3310344E-02 | 0 |
| 5 | 3.658701993 | 5.4178151E-02 | -3.6319035E-02 | 2.1348995E-02 | -6.135573E-03 | 1.163373E-03 |
| 6 | -4.565030227 | -4.9542658E-02 | 1.9390847E-02 | -6.930164E-03 | 4.564656E-03 | -8.9838E-04 |
| 7 | -6.199804335 | -9.0159362E-02 | 1.8340581E-02 | 9.35332E-05 | -3.81023E-04 | 1.93548E-05 |
| 8 | -5.239206897 | -6.093361E-02 | 1.5282104E-02 | -3.253621E-03 | 4.5016E-04 | -3.07043E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.623 | mm | 0.0185 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
