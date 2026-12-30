# Camera lens, 2 elements, 1 mm, f/3

- lens: US7110190B2/embodiment-3
- source: US7110190B2
- example: Third Embodiment, Table 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of two plastic elements by Milestone for a phone or small camera, in numbers for f = 1 mm,
f/3. The stop is at the front face; a second diaphragm between the lenses stops stray light. All
four lens faces are aspheric.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.304 | 0.2297 | 1.53 / 56 | element 1, asphere |
| 3 | 0.403 | 0.0861 | air | asphere |
| 4 | infinity | 0.0574 | air | second diaphragm |
| 5 | 1.25 | 0.244 | 1.53 / 56 | element 2, asphere |
| 6 | 6.3 | 0.2862 | air | asphere |
| 7 | infinity | 0.1148 | 1.5168 / 61 | filter |
| 8 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.18 | 6.68E-01 | -2.469E+01 | 1.121E+03 | -6.72E+03 |
| 3 | -10 | 2.183E+01 | -1.46E+02 | -1.697E+03 | 1.5E+05 |
| 5 | -7.47 | -2E+00 | -6.356E+01 | -9.07E+01 | 4.948E+03 |
| 6 | -36770 | 1.86E+00 | -5.38E+01 | 2.628E+02 | -8.16E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Third Embodiment, Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.1 | mm | 0.012 | printed | Third Embodiment, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm. Surface 1 is the aperture stop at the front vertex of
  the first lens. The aspheric terms are large because the lens is so small.
- The text calls the printed 0.1 mm behind the filter the place of the image; the paraxial image is
  at 0.1000 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
