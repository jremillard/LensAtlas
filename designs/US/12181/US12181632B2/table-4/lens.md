# Wide-angle lens, 3 elements, 1.62 mm, f/2.4

- lens: US12181632B2/table-4
- source: US12181632B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.62
- f_number: 2.4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Sony from a patent on small lenses for image sensors. It has 3 elements and 4
aspheric surfaces. The focal length is 1.62 mm at f/2.4, with a half field of 60 degrees.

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
| 1 | -1.418 | 0.05 | 1.5 / 60 | element 1, asphere |
| 2 | 0.364 | 0.828 | 1.77 / 49.2 | element 2, asphere |
| 3 | -0.315 | 0.484 | 1.5 / 30 | element 3, asphere |
| 4 | 1.258 | 0.488 | air | asphere |
| 5 | infinity | 0.05 | 1.47 / 65.4 | cover glass |
| 6 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0117 | 3.32E+00 | -5.68E+01 | 4.77E+02 | -1.59E+03 | 2.01E-14 | 2.16E-15 | 4.87E-16 | 3.48E-17 | -1.32E-19 |
| 2 | 0.367 | -1.14E+01 | 1.45E+02 | -1.95E+03 | 6.6E+03 | -6.81E-16 | -6.56E-18 | 1.89E-17 | 0 | 0 |
| 3 | -0.815 | 2.73E+00 | -2.43E+00 | 4.05E+01 | -3.45E+01 | 5.45E-13 | 1.28E-13 | 3.22E-14 | 4.95E-15 | 7.39E-16 |
| 4 | -0.214 | -9.9E-01 | 1.76E+00 | -2.07E+00 | 9.62E-01 | 3.14E-01 | -2.78E-01 | -1.26E-01 | 1.26E-02 | -6.45E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.0085 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three lenses are glued. The stop is the glued surface between lens 1 and lens 2.
- The printed total length 1.9 mm ends at the rear face of the cover glass, so the picture lies
  there.
- **Printed focal length (`f`):** 1.62 mm. The table gives 1.088 mm in air. Measured inside the
  cover glass (times its index 1.47) it is 1.599 mm, 1.3 % from the printed number, so the patent
  seems to give the focal length inside the glass. Real rays meet sharply on the rear face of the
  glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
