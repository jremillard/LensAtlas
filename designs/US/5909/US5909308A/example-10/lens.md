# Infrared relay camera lens that keeps its focus when warm, 4 lenses, 42.8 mm, f/1.7

- lens: US5909308A/example-10
- source: US5909308A
- example: Table 10 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.7
- wavelength_um: 9.0
- reading: AI

## Description

A lens by Carl Zeiss for infrared cameras at 7.5 to 10.5 µm. The front group makes a picture inside
the lens, the rear group forms it again on a cooled detector. The materials are chosen so that color
and temperature (20 ± 50 °C) hardly change the focus. This is example 10.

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
- F-number 1.7 (printed as stop number K).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.3651 | 9.798 | 2.78080 | chalcogenide glass IG6 |
| 2 | 67.419 | 0.2 | air |  |
| 3 | 34.00089 | 8.44 | 2.41224 | zinc selenide, asphere |
| 4 | 13.5531 | 7.946 | air |  |
| 5 | infinity | 2.4 | 2.41224 | zinc selenide plate, can be tilted |
| 6 | infinity | 11 | air |  |
| 7 | infinity | 25 | air | intermediate image |
| 8 | infinity | 25.705 | air | folding mirror, drawn straight |
| 9 | 60.07483 | 12.361 | 2.78080 | chalcogenide glass IG6, asphere |
| 10 | -118.4977 | 1.721 | air |  |
| 11 | -82.1878 | 7.5 | 2.21231 | zinc sulfide |
| 12 | -137.3286 | 16.5 | air |  |
| 13 | infinity | 3 | 4.00533 | germanium window |
| 14 | infinity | 10.304 | air |  |
| 15 | infinity | 19.746 | air | stop, cold shield of the detector |

Materials are refractive indices at 9 µm.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | -6.1589E-06 | -1.05043E-08 | 8.66552E-12 |
| 9 | -1 | -1.65072E-06 | 4.7796E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | at 9 um, behind the stop | 19.746 | mm | 0.05 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated at 9 µm: focal length -42.81 mm (negative, because of the intermediate image), paraxial
  image 19.737 mm behind the stop.
- The table of the patent gives thickness and material of the space in front of each surface. Here
  they are moved to the usual place. Its first thickness, 38.379 mm, is the distance from the
  entrance pupil to surface 1.
- Surface 3, third aspheric term: the patent prints .8665520E+00, the power of ten is lost. With
  E-11 the picture is as sharp over the field as in example 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
