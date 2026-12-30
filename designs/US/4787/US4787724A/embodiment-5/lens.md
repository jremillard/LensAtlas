# Camera lens, 3 elements, 100 mm, f/3.5

- lens: US4787724A/embodiment-5
- source: US4787724A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Triplet type objective with a
diaphragm arranged behind the lens system". It has 3 elements and 1 aspheric surface. The focal
length is 100 mm at f/3.5, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a focal length of 100.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.498 | 15.37 | 1.8205 / 43 | element 1 |
| 2 | 58.788 | 3.14 | air |  |
| 3 | -98.477 | 3.71 | 1.5916 / 30.9 | element 2 |
| 4 | 31.727 | 4.35 | air |  |
| 5 | 46.432 | 7.8 | 1.4914 / 57.8 | element 3 |
| 6 | -44.766 | 3.71 | air | asphere |
| 7 | infinity | 73.47878 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 8.3081E-07 | 1.3132E-08 | 3.4506E-14 | 8.4807E-20 | 2.0775E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- Table 5 has aspheric terms but lost the asterisk that names the surface. Used here: surface 6, as
  in embodiments 4 and 6, which have nearly the same lens. The light is then sharp; surfaces 1, 3
  and 5 make it worse.
- The table was read by an AI from the text of the patent and traced before it was taken.
