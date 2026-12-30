# Camera lens, 2 elements, 1 mm, f/3

- lens: US7110190B2/embodiment-4
- source: US7110190B2
- example: Fourth Embodiment, Table 4 in text.md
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
| 2 | 0.303 | 0.2295 | 1.53 / 56 | element 1, asphere |
| 3 | 0.41 | 0.0861 | air | asphere |
| 4 | infinity | 0.0574 | air | second diaphragm |
| 5 | 1.401 | 0.2438 | 1.53 / 56 | element 2, asphere |
| 6 | 7.7 | 0.2835 | air | asphere |
| 7 | infinity | 0.1147 | 1.5168 / 61 | filter |
| 8 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2 | 3.4E-01 | -1.29E+01 | 1.376E+03 | -1.04E+04 |
| 3 | -12.2 | 2.28E+01 | -1.462E+02 | -2.252E+03 | 1.673E+05 |
| 5 | -16 | -2.27E+00 | -6.18E+01 | -2.67E+02 | 6.918E+03 |
| 6 | -1000000 | 1.58E+00 | -5.41E+01 | 2.815E+02 | -9.12E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Fourth Embodiment, Table 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.1 | mm | 0.012 | printed | Fourth Embodiment, Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm. Surface 1 is the aperture stop at the front vertex of
  the first lens. The aspheric terms are large because the lens is so small.
- The text calls the printed 0.1 mm behind the filter the place of the image; the paraxial image is
  at 0.1000 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
