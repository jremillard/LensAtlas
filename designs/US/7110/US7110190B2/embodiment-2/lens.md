# Camera lens, 2 elements, 1 mm, f/3

- lens: US7110190B2/embodiment-2
- source: US7110190B2
- example: Second Embodiment, Table 2 in text.md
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
| 2 | 0.318 | 0.2303 | 1.53 / 56 | element 1, asphere |
| 3 | 0.426 | 0.1007 | air | asphere |
| 4 | infinity | 0.072 | air | second diaphragm |
| 5 | 1.034 | 0.2447 | 1.53 / 56 | element 2, asphere |
| 6 | 4.48 | 0.2589 | air | asphere |
| 7 | infinity | 0.1439 | 1.5168 / 61 | filter |
| 8 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.135 | 9.2E-01 | -2.967E+01 | 9.242E+02 | -3.665E+03 |
| 3 | -11.57 | 1.94E+01 | -1.3E+02 | -8.538E+02 | 1.079E+05 |
| 5 | -8.24 | -1.69E+00 | -4.99E+01 | 8.66E+01 | 1.416E+03 |
| 6 | 9.78 | 1.3E+00 | -4.57E+01 | 2.144E+02 | -5.86E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Second Embodiment, Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.1 | mm | 0.012 | printed | Second Embodiment, Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm. Surface 1 is the aperture stop at the front vertex of
  the first lens. The aspheric terms are large because the lens is so small.
- The text calls the printed 0.1 mm behind the filter the place of the image; the paraxial image is
  at 0.1000 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
