# Infrared relay camera lens that keeps its focus when warm, 5 lenses, 15 mm, f/1.5

- lens: US5909308A/example-1
- source: US5909308A
- example: Table 1 in text.md
- type: infrared lens
- elements: 5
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
and temperature (20 ± 50 °C) hardly change the focus. This is example 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices are from the literature for the base
  wavelength of 9 µm: IG6 2.7808, zinc selenide 2.4122, zinc sulfide 2.2123, germanium 4.0053.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, the cold shield in the exit pupil.
- F-number 1.5 (printed as stop number k).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.976 | 2.5 | 2.41224 | zinc selenide |
| 2 | 25.08658 | 0.5 | air | asphere |
| 3 | 21.909 | 5.2 | 2.78080 | chalcogenide glass IG6 |
| 4 | 86.596 | 25.902 | air |  |
| 5 | infinity | 15.823 | air |  |
| 6 | -5.543 | 2.3 | 2.41224 | zinc selenide |
| 7 | -9.3057 | 0.573 | air |  |
| 8 | 26.799 | 3.5 | 2.78080 | chalcogenide glass IG6 |
| 9 | -33.738 | 0.3 | air |  |
| 10 | 47.32405 | 1.9 | 4.00533 | germanium, asphere |
| 11 | 101.45 | 2.25 | air |  |
| 12 | infinity | 1 | 4.00533 | germanium window |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 8.75 | air | stop, cold shield of the detector |

Materials are refractive indices at 9 µm.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.00234 | 8.058753E-06 | 3.657305E-09 | 2.752318E-10 |
| 10 | -0.044066 | -6.614489E-05 | 1.76841E-07 | -7.598492E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | at 9 um, behind the stop | 8.75 | mm | 0.05 | printed | Table 1 in text.md |
| f | focal length | at 9 um, size only | -15 | mm | 0.06 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated at 9 µm: focal length -14.97 mm (negative, because of the intermediate image; the
  patent prints f' = 15 mm), paraxial image 8.731 mm behind the stop.
- The table of the patent gives thickness and material of the space in front of each surface. Here
  they are moved to the usual place. Its first thickness, 10 mm, is the distance from the entrance
  pupil to surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
