# Infrared relay camera lens that keeps its focus when warm, 4 lenses, 42.8 mm, f/1.7

- lens: US5909308A/example-8
- source: US5909308A
- example: Table 8 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -42.88
- f_number: 1.7
- half_field_deg: 7.65
- wavelength_um: 9.0
- reading: AI

## Description

A lens by Carl Zeiss for infrared cameras at 7.5 to 10.5 µm. The front group makes a picture inside
the lens, the rear group forms it again on a cooled detector. The materials are chosen so that color
and temperature (20 ± 50 °C) hardly change the focus. This is example 8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices are from the literature for the base
  wavelength of 9 µm: IG6 2.7808, zinc selenide 2.4122, zinc sulfide 2.2123, germanium 4.0053.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, the cold shield in the exit pupil.
- F-number 1.7 (printed as stop number K, entrance pupil diameter 25.22 mm).
- Half field: 7.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7553 | 9.406 | 2.78080 | chalcogenide glass IG6 |
| 2 | 69.8042 | 0.2 | air |  |
| 3 | 35.66689 | 9.427 | 2.41224 | zinc selenide, asphere |
| 4 | 14.1804 | 9.538 | air |  |
| 5 | infinity | 2.4 | 2.41224 | zinc selenide plate, can be tilted |
| 6 | infinity | 11 | air |  |
| 7 | infinity | 25 | air | intermediate image |
| 8 | infinity | 29.512 | air | folding mirror, drawn straight |
| 9 | 58.94719 | 12.103 | 2.78080 | chalcogenide glass IG6, asphere |
| 10 | -139.1986 | 1.72 | air |  |
| 11 | -92.545 | 7.5 | 2.21231 | zinc sulfide |
| 12 | -164.2894 | 16 | air |  |
| 13 | infinity | 3 | 4.00533 | germanium window |
| 14 | infinity | 10.87 | air |  |
| 15 | infinity | 19.18 | air | stop, cold shield of the detector |

Materials are refractive indices at 9 µm.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | -4.34077E-06 | -7.38508E-09 | 4.66468E-12 |
| 9 | -1 | -1.38106E-06 | 3.75062E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 9 um, size only | -42.88 | mm | 0.172 | printed | text, "f'=42.88 mm" |
| bf | image distance | at 9 um, behind the stop | 19.18 | mm | 0.05 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated at 9 µm: focal length -42.81 mm (negative, because of the intermediate image), paraxial
  image 19.160 mm behind the stop.
- The table of the patent gives thickness and material of the space in front of each surface. Here
  they are moved to the usual place. Its first thickness, 43.145 mm, is the distance from the
  entrance pupil to surface 1.
- The table prints no material for the plate of 2.4 mm. The text calls it a zinc selenide plate.
- Surface 3, third aspheric term: the patent prints .4664680E+11, which cannot be. With E-11 the
  picture is sharp over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
