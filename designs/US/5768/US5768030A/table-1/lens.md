# Short plastic camera lens with a diffractive surface, 6.19 mm, f/2.2

- lens: US5768030A/table-1
- source: US5768030A
- example: Tables 1A and 1B, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 6.19
- f_number: 2.2
- wavelength_um: 0.546
- reading: AI

## Description

A lens of three elements by Kodak for small digital cameras. A negative lens stands in front and two
thick plastic lenses behind the stop. Fine grooves on one surface correct the colors, so three
lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546 nm, calculated from the printed values. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive terms C2, C4, C6 are the light path in mm that the grooves add: C2 y² + C4 y⁴ + C6
  y⁶, with y in mm. A negative C2 focuses. The refraction-only focal length of this table is
  therefore different.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.2137 | 2.5 | 1.48914 |  |
| 2 | 2.7057 | 1.982 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 6.552 | 5.5 | 1.5681 | asphere |
| 5 | -6.9784 | 0.25 | air | diffractive |
| 6 | 5.9303 | 3.709 | 1.5681 |  |
| 7 | 6.957 | 4.256 | air | asphere |
| 8 | infinity | 1.75 | 1.5353 | glass plate |
| 9 | infinity | 0.072 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.56E-04 | 8.2023E-05 | 0 | 0 |
| 7 | 0 | 4.846E-03 | 3E-04 | -8.3477E-05 | 9.1325E-06 |

Diffractive terms, in mm of light path at 0.546 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -0.006941 | -0.0005005 | 7.3044e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the glass plate to the picture |  | 0.072 | mm | 0.05 | printed | Table 1A, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is printed 0.72. That is a misprint for 0.072: with it the total length is 20.2
  mm as printed (20.147 mm), and the light comes together there.
- The focal length is 6.18 mm in the trace (printed 6.19), that of the front lens -6.38 mm. The
  signs of the diffractive terms are chosen so that this is so and the light on the axis comes
  together best, within 0.33 wavelengths. The patent prints 6.941 E-03, 5.005E-04 and 7.3044E-05.
- The table was read by an AI from the text of the patent and traced before it was taken.
