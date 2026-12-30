# Infrared relay camera lens that keeps its focus when warm, 4 lenses, 15 mm, f/1.5

- lens: US5909308A/example-7
- source: US5909308A
- example: Table 7 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.5
- wavelength_um: 9.0
- reading: AI

## Description

A lens by Carl Zeiss for infrared cameras at 7.5 to 10.5 µm. The front group makes a picture inside
the lens, the rear group forms it again on a cooled detector. The materials are chosen so that color
and temperature (20 ± 50 °C) hardly change the focus. This is example 7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices are from the literature for the base
  wavelength of 9 µm: IG6 2.7808, zinc selenide 2.4122, zinc sulfide 2.2123, germanium 4.0053.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, the cold shield in the exit pupil.
- F-number 1.5 (printed as stop number k).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.3815 | 3.6 | 2.78080 | chalcogenide glass IG6 |
| 2 | 49.8447 | 1 | air |  |
| 3 | 800 | 2.5 | 2.41224 | zinc selenide, asphere |
| 4 | 61.5954 | 22.544 | air |  |
| 5 | infinity | 26.75 | air | intermediate image |
| 6 | 13.8307 | 2.2 | 2.21231 | zinc sulfide, asphere |
| 7 | 11.0599 | 0.3 | air |  |
| 8 | 11.1423 | 3 | 2.78080 | chalcogenide glass IG6 |
| 9 | 52.5847 | 1 | air |  |
| 10 | infinity | 1 | 4.00533 | germanium window |
| 11 | infinity | 2 | air |  |
| 12 | infinity | 8.75 | air | stop, cold shield of the detector |

Materials are refractive indices at 9 µm.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1 | -7.141412E-06 | 2.451556E-08 |
| 6 | -1 | -2.700965E-05 | -2.305985E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | at 9 um, behind the stop | 8.75 | mm | 0.05 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated at 9 µm: focal length -14.98 mm (negative, because of the intermediate image), paraxial
  image 8.742 mm behind the stop.
- The table of the patent gives thickness and material of the space in front of each surface. Here
  they are moved to the usual place. Its first thickness, 52.856 mm, is the distance from the
  entrance pupil to surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
