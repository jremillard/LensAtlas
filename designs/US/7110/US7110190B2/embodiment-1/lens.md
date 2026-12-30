# Camera lens, 2 elements, 1 mm, f/3

- lens: US7110190B2/embodiment-1
- source: US7110190B2
- example: First Embodiment, Table 1 in text.md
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
| 2 | 0.38 | 0.213 | 1.53 / 56 | element 1, asphere |
| 3 | 0.547 | 0.1217 | air | asphere |
| 4 | infinity | 0.1521 | air | second diaphragm |
| 5 | 0.7 | 0.2434 | 1.53 / 56 | element 2, asphere |
| 6 | 2.536 | 0.263 | air | asphere |
| 7 | infinity | 0.1521 | 1.5168 / 61 | filter |
| 8 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.1 | -3E-01 | 6E+00 | 3.37E+02 | -3.788E+03 |
| 3 | -14.3 | 1.13E+01 | -8.41E+01 | 1.937E+03 | -6.97E+03 |
| 5 | -2.7 | 9.2E-01 | -1.78E+01 | 8.67E+01 | -2.249E+02 |
| 6 | 6.8 | 3.3E+00 | -2.75E+01 | 8.66E+01 | -1.361E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | First Embodiment, Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.1 | mm | 0.012 | printed | First Embodiment, Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm. Surface 1 is the aperture stop at the front vertex of
  the first lens. The aspheric terms are large because the lens is so small.
- The text calls the printed 0.1 mm behind the filter the place of the image; the paraxial image is
  at 0.1000 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
