# Scanner lens for color originals, 6 elements, 26.8 mm, f/5

- lens: US9402012B2/example-2
- source: US9402012B2
- example: Example 2, Tables 4 and 5, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 5
- half_field_deg: 29.575
- wavelength_um: 0.5461
- reading: AI

## Description

A lens by Ricoh that images one line of an original, 305 mm long, on a line sensor. The large
aspheric meniscus near the sensor flattens the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 265.12 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.575 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.254 | 1.93 | 1.68084 / 54.64 | element 1, asphere |
| 2 | -46.92 | 1.2 | 1.59910 / 38.97 | element 2 |
| 3 | 15.945 | 1.14 | air |  |
| 4 | infinity | 1.4 | air | stop |
| 5 | -200.858 | 1.2 | 1.65222 / 33.53 | element 3 |
| 6 | 57.351 | 0.52 | air |  |
| 7 | 23.79 | 3.28 | 1.59732 / 67.37 | element 4 |
| 8 | -8.472 | 4.13 | 1.51045 / 60.98 | element 5 |
| 9 | -18.286 | 11.3 | air |  |
| 10 | -10.124 | 4.5 | 1.53342 / 56.15 | element 6, asphere |
| 11 | -229.136 | 1 | air | asphere |
| 12 | infinity | 0.7 | 1.51825 / 63.93 | cover glass |
| 13 | infinity | 4.946 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.01569E-05 | -6.60638E-07 | -6.94254E-09 | 1.17337E-11 |
| 10 | 0 | -1.9043E-04 | 4.85524E-07 | 1.42003E-08 | -1.93143E-10 |
| 11 | 0 | -1.67438E-04 | 1.13952E-06 | -4.5377E-09 | 7.39001E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the last lens element divided by the focal length of the whole lens |  | -0.75 |  | 0.006 | printed | Table 6 in text.md: fr/f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 4 prints a space of 0.10 between the contact glass and surface 3, which cannot be the
  distance to an original of this size, and no number for the back focus. The object distance is
  worked out from the printed angle of view (59.15 degrees) and object height (152.4 mm), measured
  from the entrance pupil. The space behind the cover glass is the paraxial image.
- The contact glass (3.2 mm of 1.51825 / 63.93, directly on the original) is left out. Surface 1
  here is surface 3 of the patent.
- The indices are at the e line.
- The focal length of the table is 26.83 mm, the magnification -0.1192. The patent prints neither.
- The table was read by an AI from the text of the patent and traced before it was taken.
