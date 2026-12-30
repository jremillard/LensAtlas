# Miniature camera lens, 5 elements, 8.11 mm, f/2.4

- lens: US11927827B2/example-1
- source: US11927827B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.11
- f_number: 2.4
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 8.11 mm at f/2.4, with a half field of 17.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8181 | air | stop |
| 2 | 1.9042 | 1.1907 | 1.535 / 55.69 | element 1, asphere |
| 3 | 1451.4820 | 0.0808 | air | asphere |
| 4 | 3.1488 | 0.3917 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.9628 | 0.4859 | air | asphere |
| 6 | -3.5738 | 0.4145 | 1.614 / 25.59 | element 3, asphere |
| 7 | -36.1750 | 2.0247 | air | asphere |
| 8 | 13.2463 | 0.34 | 1.535 / 55.69 | element 4, asphere |
| 9 | 3.0044 | 0.3755 | air | asphere |
| 10 | 55.0469 | 0.8747 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.7795 | 0.7099 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.1012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2264326 | -1.138967E-02 | 4.710091E-02 | -9.399819E-02 | 1.172622E-01 | -9.362472E-02 | 4.763048E-02 | -1.493843E-02 | 2.632889E-03 | -2.007209E-04 |
| 3 | 0.01548297 | -5.943091E-02 | 2.130992E-01 | -3.822886E-01 | 4.224537E-01 | -3.010684E-01 | 1.38622E-01 | -3.998518E-02 | 6.587571E-03 | -4.744678E-04 |
| 4 | 0.7543238 | -8.293443E-02 | 1.640816E-01 | -1.494988E-01 | -8.653903E-02 | 3.902929E-01 | -4.401323E-01 | 2.48767E-01 | -7.220086E-02 | 8.602467E-03 |
| 5 | -0.723153 | -4.041004E-02 | 1.581639E-01 | -3.322999E-01 | 7.381323E-01 | -1.009058E+00 | 8.447449E-01 | -2.919897E-01 | -7.970703E-02 | 6.864608E-02 |
| 6 | -11.41201 | 1.481442E-01 | -5.981454E-01 | 2.879886E+00 | -8.247626E+00 | 1.494147E+01 | -1.722685E+01 | 1.227315E+01 | -4.938038E+00 | 8.612866E-01 |
| 7 | 9.877481 | 1.318366E-01 | 1.234442E-02 | 6.839746E-03 | -7.328314E-02 | 1.317707E-01 | -1.240035E-01 | 5.364793E-02 | -8.55001E-03 | 3.225761E-03 |
| 8 | -10 | -1.150519E-01 | 8.464915E-02 | -5.450376E-02 | 3.118906E-02 | -1.56971E-02 | 5.947474E-03 | -1.445605E-03 | 1.940264E-04 | -1.080526E-05 |
| 9 | 0.5385719 | -1.405279E-01 | 4.952439E-02 | 1.861292E-03 | -1.411069E-02 | 7.606838E-03 | -2.191016E-03 | 3.916112E-04 | -4.22172E-05 | 2.100217E-06 |
| 10 | 7.911292 | 6.342125E-03 | -6.438674E-02 | 6.523173E-02 | -3.326206E-02 | 9.764386E-03 | -1.685124E-03 | 1.642624E-04 | -7.902495E-06 | 1.229188E-07 |
| 11 | 0.7484142 | 1.252602E-02 | -3.287659E-02 | 2.252685E-02 | -7.897519E-03 | 1.543629E-03 | -1.609832E-04 | 7.647268E-06 | -8.265741E-08 | -1.457658E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.11 | mm | 0.0324 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.5 deg | 2.56 | mm | 0.0256 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.95 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
