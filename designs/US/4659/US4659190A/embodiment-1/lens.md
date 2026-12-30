# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4659190A/embodiment-1
- source: US4659190A
- example: Embodiment 1 in text.md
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
| 1 | 27.345 | 10.2642 | 1.713 / 53.84 | element 1 |
| 2 | 66.4902 | 2.9326 | air |  |
| 3 | -170.0328 | 2.9326 | 1.7847 / 26.22 | element 2 |
| 4 | 40.3043 | 3.8124 | air |  |
| 5 | 49.0974 | 9.795 | 1.62588 / 35.7 | element 3 |
| 6 | -76.4065 | 16.013 | air |  |
| 7 | -16.3299 | 3.8124 | 1.49216 / 57.5 | element 4 |
| 8 | -22.7751 | 50.29698 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.6357E-07 | -9.6563E-09 | 4.8176E-12 | 5.9552E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| f_123 | focal length of the first three components |  | 70.308 | mm | 0.281 | printed | Embodiment 1 in text.md |
| f_4 | focal length of the fourth component |  | -145.663 | mm | 0.583 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed. Behind surface 6 the light over the whole field is by far
  the sharpest, so this surface is used for drawings and ray traces.
- The half field is half of the "around 63 degrees" that the text names for all embodiments.
- The table is scaled to a focal length of 100 mm.
- The printed telephoto ratio and the focal lengths of the first three components and of the fourth
  follow from the table.
- The place of the stop is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
