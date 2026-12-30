# Camera lens, 1 elements, 2 mm, f/2.8

- lens: US6995928B2/example-3
- source: US6995928B2
- example: Example 3, table 3 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: AI

## Description

A one-lens camera for phones by Enplas, from the patent "Wide-angle optical system for solid image
pickup element". A single thick plastic lens with two aspheric faces stands behind the stop, with a
cover glass in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.65 | 1.41 | 1.525 / 56 | element 1, asphere |
| 3 | -2.06 | 0.3 | air | asphere |
| 4 | infinity | 0.7 | 1.518 / 64 | cover glass |
| 5 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.51 | 2.34E-01 | -8.51E+00 | 3.49E+01 | 1E+00 |
| 3 | -1.32 | 1.96E-01 | -2.3E-01 | 4.13E-01 | 3.88E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | Example 3, table 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.65 | mm | 0.012 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed 2.00 mm; the table gives 2.008 mm. The radii are printed with two or
  three decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
