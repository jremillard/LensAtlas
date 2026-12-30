# Miniature camera lens, 5 elements, 6.027 mm, f/3

- lens: US8804254B2/embodiment-3
- source: US8804254B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.027
- f_number: 3
- half_field_deg: 39.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 6.027 mm at f/3, with a half field of 39.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: 0.2056 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -400 | 2.187 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -3.4091 | 0.3728 | air | asphere |
| 3 | 5.366 | 0.6639 | 1.634 / 23.9 | element 2, asphere |
| 4 | 2.2956 | 0.3238 | air | asphere |
| 5 | 6.6288 | 0.6825 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -16.3429 | 1.6121 | air | asphere |
| 7 | -2.7222 | 0.6456 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -1.5772 | 0.0569 | air | asphere |
| 9 | 5.6191 | 1.4146 | 1.5346 / 56.16 | element 5, asphere |
| 10 | 1.7763 | 0.62 | air | asphere |
| 11 | infinity | 0.3 | 1.5167 / 64.19 |  |
| 12 | infinity | 1.1515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.3623E-03 | 1.5584E-04 | -4.8736E-05 | 3.90069E-06 | 0 | 0 |
| 2 | -6.4484 | 9.8646E-03 | -8.3812E-03 | 3.3896E-03 | -7.8633E-04 | 8.0759E-05 | 0 |
| 3 | -9.7224 | 1.081E-02 | -6.1603E-03 | 1.1717E-03 | -2.4139E-06 | 0 | 0 |
| 4 | -1.5699 | -2.77E-02 | 1.23E-02 | -4.7933E-03 | 1.15E-03 | -1.3477E-04 | 0 |
| 5 | 0 | -6.5079E-03 | 2.7239E-03 | 7.0239E-05 | 4.1618E-05 | -2.0729E-05 | 0 |
| 6 | 0 | -5.2752E-04 | -6.8032E-04 | -3.4845E-04 | 2.0978E-04 | -8.5076E-06 | 0 |
| 7 | 0.1681 | 3.26E-02 | -1.4164E-03 | -1.7311E-04 | 4.5567E-05 | -3.1961E-06 | 0 |
| 8 | -2.3537 | 1.4097E-04 | 1.4685E-03 | 6.2108E-05 | -4.0905E-05 | 1.584E-06 | 1.7365E-07 |
| 9 | -5.2912 | -1.83E-02 | 1.3137E-03 | -2.8475E-05 | 0 | 0 | 0 |
| 10 | -5.7931 | -9.4451E-03 | 6.8351E-04 | -4.6468E-05 | 1.3559E-06 | -1.19427E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.0268 | mm | 0.0241 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 6.392 | mm | 0.0511 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.829 | mm | 0.0546 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 8.876 | mm | 0.071 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.835 | mm | 0.0467 | printed | lens table of Embodiment 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.552 | mm | 0.0444 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives the object at 450 mm; the printed image distance is the focus for that object.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -6.90746). The patent means something else, or the number was misread.
