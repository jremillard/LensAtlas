# Wide-angle lens, 5 elements, 4.596 mm, f/4

- lens: US12228710B1/table-2
- source: US12228710B1
- example: Table 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.596
- f_number: 4
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by THE INSTITUTE OF OPTICS AND ELECTRONICS, THE CHINESE ACADEMY OF SCIENCES from
the patent "Ultra-wide angle broadband polarization imaging system based on metasurface, and
detection apparatus". It has 5 elements. The focal length is 4.596 mm at f/4, with a half field of
89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Metasurface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the wavelength
  of 1.3 um, first order. At another wavelength λ the path is φ λ / 1.3 (λ in um): the phase is the
  same at all wavelengths. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 6.
- F-number 4 (focal length divided by entrance pupil diameter).
- Half field: 89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.8 | 1.517 / 64.199 | element 1 |
| 2 | 6.372 | 10.918 | air |  |
| 3 | infinity | 2.5 | 1.458 / 67.821 | element 2 |
| 4 | infinity | 0.45 | 1.768 / 72.237 | element 3 |
| 5 | infinity | 1.4 | air |  |
| 6 | infinity | 2.8 | air | stop |
| 7 | infinity | 3.6 | 1.816 / 46.549 | element 4 |
| 8 | -13.614 | 1 | air |  |
| 9 | 19 | 3.3 | 1.816 / 46.549 | element 5 |
| 10 | -45.239 | 1.5 | air |  |
| 11 | infinity | 0.475 | 1.768 / 72.237 | filter or cover glass, diffractive |
| 12 | infinity | 8.018 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 11 | -3.150108E-03 | 1.478946E-05 | -6.173234E-07 | 1.552417E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.596 | mm | 0.0203 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Surface 11 is a metasurface. The patent prints its phase in radians over the height in mm (Table
  3); here it is an optical path at 1.3 um, the middle of the band of 0.9 to 1.7 um. The indices of
  the table are those of the d line. With the indices of these glasses at 0.9, 1.3 and 1.7 um and
  the metasurface the focal length stays between 4.56 and 4.58 mm and the focus moves by less than
  0.08 mm; without it the focus moves by 0.22 mm. So the sign of the phase is right.
