# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4659190A/embodiment-3
- source: US4659190A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very short camera lens by Olympus for compact 35 mm cameras, from the patent "Compact photographic
camera lens system having an aspherical surface of short overall length". Three positive and
negative glass elements in front act like a triplet whose last component is cemented. Far behind
them stands a hollow plastic lens with one aspheric face. It makes the lens shorter than its focal
length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.7092 | 8.7977 | 1.741 / 52.68 | element 1 |
| 2 | 106.7411 | 2.0528 | air |  |
| 3 | -388.0983 | 2.9326 | 1.80518 / 25.43 | element 2 |
| 4 | 69.5001 | 8.4165 | air |  |
| 5 | 123.2508 | 2.6394 | 1.51633 / 64.15 | element 3 |
| 6 | 44.6919 | 12.0235 | 1.62012 / 49.66 | element 4 |
| 7 | -114.4013 | 16.2438 | air |  |
| 8 | -19.0197 | 3.4311 | 1.49216 / 57.5 | element 5 |
| 9 | -31.5797 | 42.87573 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.9703E-07 | -1.2836E-08 | 2.9033E-11 | -4.1649E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| f_123 | focal length of the first three components |  | 68.446 | mm | 0.274 | printed | Embodiment 3 in text.md |
| f_4 | focal length of the fourth component |  | -106.789 | mm | 0.427 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed. Behind surface 7 the light over the whole field is by far
  the sharpest, so this surface is used for drawings and ray traces.
- The half field is half of the "around 63 degrees" that the text names for all embodiments.
- The table is scaled to a focal length of 100 mm.
- The printed telephoto ratio and the focal lengths of the first three components and of the fourth
  follow from the table.
- The place of the stop is not printed.
- The term A6 is printed "=0.12836 x 10^-7". The first sign is read as minus: the claim asks for a
  surface that bends away in this direction, and the other embodiments have the minus sign too.
- The table was read by an AI from the text of the patent and traced before it was taken.
