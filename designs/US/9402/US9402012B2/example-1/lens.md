# Scanner lens for color originals, 6 elements, 26.9 mm, f/5

- lens: US9402012B2/example-1
- source: US9402012B2
- example: Example 1, Tables 1 and 2, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 5
- half_field_deg: 29.535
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

- Object at a distance of 265.08 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.34 | 2.07 | 1.69661 / 52.93 | element 1, asphere |
| 2 | -49.035 | 1.79 | 1.59910 / 38.97 | element 2 |
| 3 | 11.688 | 0.98 | air |  |
| 4 | infinity | 1.51 | air | stop |
| 5 | -41.59 | 1.22 | 1.65222 / 33.53 | element 3 |
| 6 | -450 | 0.2 | air |  |
| 7 | 30.778 | 3.5 | 1.59732 / 67.37 | element 4 |
| 8 | -7.117 | 1.29 | 1.51825 / 63.93 | element 5 |
| 9 | -17.457 | 15.45 | air |  |
| 10 | -11.257 | 4.49 | 1.53342 / 56.15 | element 6, asphere |
| 11 | -77.089 | 1 | air | asphere |
| 12 | infinity | 0.7 | 1.51825 / 63.93 | cover glass |
| 13 | infinity | 3.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.58232E-05 | -8.10914E-07 | -1.26258E-08 | 7.49968E-11 |
| 10 | 0 | -1.02389E-04 | 6.47512E-07 | 1.44989E-09 | -2.88058E-11 |
| 11 | 0 | -1.28623E-04 | 7.45131E-07 | -2.50969E-09 | 3.23548E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the last lens element divided by the focal length of the whole lens |  | -0.94 |  | 0.006 | printed | Table 3 in text.md: fr/f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 1 prints a space of 0.10 between the contact glass and surface 3, which cannot be the
  distance to an original of this size, and no number for the back focus. The object distance is
  worked out from the printed angle of view (59.07 degrees) and object height (152.4 mm), measured
  from the entrance pupil. The space behind the cover glass is the paraxial image.
- The contact glass (3.2 mm of 1.51825 / 63.93, directly on the original) is left out. Surface 1
  here is surface 3 of the patent.
- The indices are at the e line.
- The focal length of the table is 26.88 mm, the magnification -0.1192. The patent prints neither.
- The table was read by an AI from the text of the patent and traced before it was taken.
