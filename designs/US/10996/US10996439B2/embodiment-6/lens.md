# Wide-angle lens, 5 elements, f/1.55

- lens: US10996439B2/embodiment-6
- source: US10996439B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 1.55
- half_field_deg: 51.19
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has
5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 2.68 mm,
with a half field of 51.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.0515 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.1636 | 1.5088 | 1.53 / 55.8 | element 1, asphere |
| 2 | -2.7766 | 0.2011 | air | asphere |
| 3 | 3.9558 | 0.9187 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.6632 | 1.4407 | air | asphere |
| 5 | 10.3352 | 1.2191 | 1.53 / 55.8 | element 3, asphere |
| 6 | -6.6093 | 0.4154 | air | asphere |
| 7 | 3.0231 | 1.8903 | 1.53 / 55.8 | element 4, asphere |
| 8 | -14.2687 | 0.6928 | air | asphere |
| 9 | 2.321 | 1.2657 | 1.62 / 23.5 | element 5, asphere |
| 10 | 2.0614 | 0.8545 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.2 |  |
| 12 | infinity | 0.0921 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.3275 | 6.2659E-03 | -5.9802E-04 | 4.2501E-05 | -1.9293E-06 | 5.4198E-08 | -8.5643E-10 | 5.9122E-12 |
| 2 | -13.6091 | 7.3792E-03 | -1.0189E-03 | 1.1126E-04 | -7.6866E-06 | 3.1636E-07 | -6.9773E-09 | 6.2871E-11 |
| 3 | 1.1901 | 1.3749E-02 | -1.5143E-02 | 6.4321E-03 | -1.6159E-03 | 2.2106E-04 | -1.509E-05 | 3.467E-07 |
| 4 | 0.2038 | -6.1876E-02 | 7.6986E-02 | -1.1055E-01 | 1.1076E-01 | -6.5856E-02 | 2.004E-02 | -2.3824E-03 |
| 5 | 7.8001 | -7.5171E-03 | 4.5988E-03 | -5.2098E-03 | 3.1366E-03 | -9.6631E-04 | 1.4611E-04 | -8.6597E-06 |
| 6 | 5.8371 | -5.2585E-02 | 1.9331E-02 | -7.4046E-03 | 1.5242E-03 | -1.0935E-04 | -6.4066E-06 | 9.2434E-07 |
| 7 | -8.1015 | -1.0349E-02 | 5.2755E-03 | -2.127E-03 | 4.735E-04 | -5.6499E-05 | 3.3914E-06 | -8.0435E-08 |
| 8 | 23.1813 | -4.4764E-02 | 1.7924E-02 | -4.7375E-03 | 8.4271E-04 | -8.6118E-05 | 4.5183E-06 | -9.4324E-08 |
| 9 | -0.8392 | -6.2792E-02 | 4.652E-03 | -8.89E-04 | 5.5959E-04 | -1.1964E-04 | 1.097E-05 | -3.8216E-07 |
| 10 | -1.9615 | -1.9007E-02 | -7.5421E-03 | 4.3545E-03 | -1.0907E-03 | 1.4769E-04 | -1.015E-05 | 2.7401E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.0921 | mm | 0.054 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 2.71 | mm | 0.0381 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.1 %
  short (2.680 instead of 2.71 mm).
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.68 mm follows from the table.
