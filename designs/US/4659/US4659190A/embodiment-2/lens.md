# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4659190A/embodiment-2
- source: US4659190A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very short camera lens by Olympus for compact 35 mm cameras, from the patent "Compact photographic
camera lens system having an aspherical surface of short overall length". Three positive and
negative glass elements in front act like a triplet. Far behind them stands a hollow plastic lens
with one aspheric face. It makes the lens shorter than its focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.1336 | 9.9707 | 1.6935 / 53.23 | element 1 |
| 2 | 75.7176 | 2.9326 | air |  |
| 3 | -155.5389 | 2.9326 | 1.7847 / 26.22 | element 2 |
| 4 | 41.2871 | 4.1056 | air |  |
| 5 | 55.105 | 9.7947 | 1.63636 / 35.37 | element 3 |
| 6 | -71.0312 | 15.6137 | air |  |
| 7 | -17.1978 | 3.8123 | 1.49216 / 57.5 | element 4 |
| 8 | -25.1689 | 50.28292 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.444E-07 | -8.2134E-09 | 4.8225E-12 | 5.9341E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| f_123 | focal length of the first three components |  | 68.636 | mm | 0.275 | printed | Embodiment 2 in text.md |
| f_4 | focal length of the fourth component |  | -131.001 | mm | 0.524 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed. Behind surface 6 the light over the whole field is by far
  the sharpest, so this surface is used for drawings and ray traces.
- The half field is half of the "around 63 degrees" that the text names for all embodiments.
- The term A6 is printed "-0182134 x 10^-8" in the description and -0.82134 x 10^-8 in the claims;
  the claims are right (-8.2134E-09, was read as -1.82134E-09).
- The table is scaled to a focal length of 100 mm.
- The printed telephoto ratio and the focal lengths of the first three components and of the fourth
  follow from the table.
- The place of the stop is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
