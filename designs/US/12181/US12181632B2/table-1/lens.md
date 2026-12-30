# Wide-angle lens, 3 elements, 1.1 mm, f/2.5

- lens: US12181632B2/table-1
- source: US12181632B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.1
- f_number: 2.5
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Sony from a patent on small lenses for image sensors. It has 3 elements and 4
aspheric surfaces. The focal length is 1.1 mm at f/2.5, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.489 | 0.05 | 1.5 / 60 | element 1, asphere |
| 2 | 0.258 | 0.696 | 1.77 / 49.2 | element 2, asphere |
| 3 | -0.204 | 0.266 | 1.5 / 30 | element 3, asphere |
| 4 | 0.645 | 0.289 | air | asphere |
| 5 | infinity | 0.05 | 1.47 / 65.4 | cover glass |
| 6 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.979 | 6.72E+00 | -2.14E+02 | 3.5E+03 | -2.54E+04 | -6.98E-11 | -8.86E-12 | -4.95E-13 | -3.82E-15 | -4.57E-19 |
| 2 | 0.221 | -2.44E+01 | 5.24E+02 | -1.53E+04 | 1.36E+05 | 5.21E-11 | 1.45E-12 | 0 | 0 | 0 |
| 3 | -0.995 | 7.74E+00 | 1.31E+01 | 3.46E+01 | -1.61E+02 | -4.51E-06 | 1.02E-08 | -1.64E-09 | -2.84E-10 | -2.44E-11 |
| 4 | -1 | -4.06E+00 | 1.59E+01 | -3.33E+01 | 1.07E+00 | 9.85E+01 | 5.31E+01 | -6.1E+02 | 6.12E+02 | -1.49195E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1 | mm | 0.0064 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three lenses are glued. The stop is the glued surface between lens 1 and lens 2.
- The printed total length 1.35 mm ends at the rear face of the cover glass, so the picture lies
  there.
- **Printed focal length (`f`):** 1.1 mm. The table gives 0.739 mm in air. Measured inside the cover
  glass (times its index 1.47) it is 1.087 mm, 1.3 % from the printed number, so the patent seems to
  give the focal length inside the glass. Real rays meet sharply on the rear face of the glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
