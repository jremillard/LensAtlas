# Zoom lens, 11 elements, 1 to 1.4774 mm, f/3.5

- lens: US4159865A/embodiment-ii
- source: US4159865A
- example: Embodiment II in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.4774
- f_number: 3.5
- half_field_deg: 43 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 11 elements and 1
aspheric surface. The focal length is 1 to 1.4774 mm at f/3.5, with a half field of 43 to 31.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 43 | 0.84564 | 1.523088 |
| 2 | 1.1574 | 3.5 | not given | 0.4872 | 1.647453 |
| 3 | 1.4774 | 3.5 | 31.7 | 0.0214 | 1.883743 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.31247 | 0.10334 | 1.62299 / 58.2 | element 1, asphere |
| 2 | 1.01729 | 0.53234 | air |  |
| 3 | 2.85951 | 0.12401 | 1.64769 / 33.8 | element 2 |
| 4 | 5.63059 | 0.02067 | air |  |
| 5 | 5.71514 | 0.0744 | 1.62299 / 58.2 | element 3 |
| 6 | 0.91837 | 0.19381 | air |  |
| 7 | 1.01447 | 0.16948 | 1.744 / 44.8 | element 4 |
| 8 | 1.77327 | d8 | air |  |
| 9 | 2.23411 | 0.09218 | 1.60311 / 60.7 | element 5 |
| 10 | 19.2399 | 0.0124 | air |  |
| 11 | 1.34674 | 0.11161 | 1.60311 / 60.7 | element 6 |
| 12 | 6.4384 | 0.17223 | air |  |
| 13 | infinity | 0.11901 | air | stop |
| 14 | 2.51286 | 0.13173 | 1.60311 / 60.7 | element 7 |
| 15 | -2.15943 | 0.07998 | air |  |
| 16 | -0.84421 | 0.11574 | 1.62007 / 36.3 | element 8 |
| 17 | 1.54786 | 0.06452 | air |  |
| 18 | -2.5217 | 0.04134 | 1.80518 / 25.4 | element 9 |
| 19 | 6.0344 | 0.12401 | 1.713 / 53.9 | element 10 |
| 20 | -0.9166 | 0.02067 | air |  |
| 21 | -5.97822 | 0.10334 | 1.7725 / 49.7 | element 11 |
| 22 | -1.61916 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.9469E-02 | 1.3667E-03 | -4.2675E-05 | 8.3883E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.022 | printed | Embodiment II in text.md |
| f_2 | focal length | position 2 | 1.1574 | mm | 0.022 | printed | Embodiment II in text.md |
| f_3 | focal length | position 3 | 1.4774 | mm | 0.022 | printed | Embodiment II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.84421 for the radius of surface 16. The minus sign is lost: the printed table
  of ray heights has the power of -0.84421 at this surface.
- The focal lengths of the table are 1.9, 2.1 and 0.8 percent longer than printed. The table of ray
  heights belongs to a slightly different lens: from it the last lens has the glass 1.8061 and the
  rear radius -1.6337, and space 8 is 0.8515 at the wide end and closed at the tele end. That lens
  has the printed focal lengths, 1.000 and 1.4775. The lens table is given here as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
