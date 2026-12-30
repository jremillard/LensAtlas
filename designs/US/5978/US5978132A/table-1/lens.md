# Two-lens infrared relay for a cooled detector, f 15 mm, f/1.5

- lens: US5978132A/table-1
- source: US5978132A
- example: Table 1 (figure 1), in text.md
- type: infrared lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 9.0
- reading: AI

## Description

Two lenses that stand between the scanner of a thermal camera and its cooled detector. The first
lens makes an intermediate image, the second one images it again on the detector and puts the exit
pupil exactly on the cold shield. The materials keep it sharp from -40 to 70 degrees C.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices are from the literature for the
  printed center wavelength of 9 um: IG6 2.7808, germanium 4.0053.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number 1.5 (printed as stop number K, full opening).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.627 | 3.25 | 2.78080 | chalcogenide glass IG6, asphere |
| 2 | 36.088 | 26.796 | air |  |
| 3 | infinity | 29.146 | air | intermediate image |
| 4 | 13.228 | 2.9 | 2.78080 | chalcogenide glass IG6, asphere |
| 5 | 48.5297 | 2.3 | air |  |
| 6 | infinity | 1 | 4.00533 | germanium window |
| 7 | infinity | 2.75 | air |  |
| 8 | infinity | 8 | air | stop, cold shield of the detector |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1 | 5.7143E-06 | 5.7601E-09 | 0 |
| 4 | -1 | 4.3329E-06 | 2.5826E-07 | -3.7092E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | at 9 um, behind the stop | 8 | mm | 0.05 | printed | text, "exit pupil lies 8.000 mm forward of the image plane"; table, 10.750 behind the window |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 15.0 mm (negative, because of the intermediate image) is
  calculated from the table.
- The table begins with "Object 53.858". The table only works for parallel light: then the
  intermediate image lies within 0.1 mm of its printed place and the last image within 0.04 mm. So
  53.858 is not an object distance; it is probably the distance of the entrance pupil, which the
  text puts in front of the lenses.
- The basic form of the aspheric surfaces is a parabola, as the text says, so K = -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
