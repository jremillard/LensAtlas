# Projection lens, 6 elements, 17.07 mm

- lens: US8985776B2/example-1
- source: US8985776B2
- example: Example 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.07
- half_field_deg: 15.3942
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sypro Optics from the patent "Projection objective having four groups for
projecting light onto a projection surface and a projector including the projection objective". It
has 6 elements with 4 aspheric surfaces. The focal length is 17.07 mm, with a half field of 15.3942
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 900 from surface 1.
- Stop: 0.6 behind surface 3, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 15.3941927449 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.05 | 6.571 | 1.63191 / 23.4 | asphere |
| 2 | 4.107 | 1.6 | air | asphere |
| 3 | 27.608 | 2.76 | 1.713 / 53.9 |  |
| 4 | -3.916 | 0.5 | 1.6398 / 34.5 |  |
| 5 | infinity | 1.37 | air |  |
| 6 | -5.82 | 2.97 | 1.49176 / 57.4 | asphere |
| 7 | -7.27 | 0.36 | air | asphere |
| 8 | -48.56 | 3.4 | 1.618 / 63.3 |  |
| 9 | -8.547 | 0.5 | air |  |
| 10 | infinity | 0.7 | 1.51007 / 63.4 | plane plate |
| 11 | infinity | 12.15 | air |  |
| 12 | 15.478 | 2 | 1.84666 / 23.8 |  |
| 13 | 26.07 | 1.5 | air |  |
| 14 | infinity | 0.62 | 1.51007 / 63.4 | plane plate |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.01201 | 6.774E-05 | -4.524E-06 | 2.294E-07 | -3.23E-09 |
| 2 | -0.000645 | 1.098E-04 | 6.549E-05 | 2.996E-06 | -7.275E-09 |
| 6 | -2.916 | -1.426E-03 | 4.43E-05 | 3.259E-06 | 5.272E-09 |
| 7 | -0.08798 | 2.561E-04 | 3.505E-06 | 5.538E-07 | 1.652E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.07 | mm | 0.0683 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the first lens is missing in the table (D1). 6.571 is calculated from the printed
  focal length. With it the image also lies on the display within 0.2 mm and is sharp; the first
  lenses of the other two examples are 6.31 and 6.81 thick.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp over
  the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
