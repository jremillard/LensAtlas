# Infrared relay camera lens that keeps its focus when warm, 5 lenses, 42.8 mm, f/1.7

- lens: US5909308A/example-9
- source: US5909308A
- example: Table 9 in text.md
- type: infrared lens
- elements: 5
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
and temperature (20 ± 50 °C) hardly change the focus. This is example 9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices are from the literature for the base
  wavelength of 9 µm: IG6 2.7808, zinc selenide 2.4122, zinc sulfide 2.2123, germanium 4.0053.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17, the cold shield in the exit pupil.
- F-number 1.7 (printed as stop number K).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.2915 | 7.742 | 2.78080 | chalcogenide glass IG6 |
| 2 | 58.6324 | 0.2 | air |  |
| 3 | 34.96675 | 9.157 | 2.41224 | zinc selenide, asphere |
| 4 | 16.1384 | 11.909 | air |  |
| 5 | infinity | 2.4 | 2.41224 | zinc selenide plate, can be tilted |
| 6 | infinity | 11 | air |  |
| 7 | infinity | 25 | air | intermediate image |
| 8 | infinity | 29.056 | air | folding mirror, drawn straight |
| 9 | 574.8175 | 8.358 | 2.78080 | chalcogenide glass IG6 |
| 10 | -89.6436 | 0.2 | air |  |
| 11 | 35.3622 | 7.877 | 2.78080 | chalcogenide glass IG6 |
| 12 | 52.0841 | 6.688 | air |  |
| 13 | -68.7404 | 7.5 | 2.21231 | zinc sulfide, asphere |
| 14 | -245.3063 | 3.263 | air |  |
| 15 | infinity | 3 | 4.00533 | germanium window |
| 16 | infinity | 13.187 | air |  |
| 17 | infinity | 16.863 | air | stop, cold shield of the detector |

Materials are refractive indices at 9 µm.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1 | -2.69533E-06 | -3.93693E-09 |
| 13 | -1 | 4.74055E-06 | -2.78672E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | at 9 um, behind the stop | 16.863 | mm | 0.05 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated at 9 µm: focal length -42.81 mm (negative, because of the intermediate image), paraxial
  image 16.843 mm behind the stop.
- The table of the patent gives thickness and material of the space in front of each surface. Here
  they are moved to the usual place. Its first thickness, 31.6 mm, is the distance from the entrance
  pupil to surface 1.
- Surface 10: the patent prints the radius 89.6436. With -89.6436 the lens has the same focal length
  as the other two of this kind, the picture is at the printed distance and sharp; with the printed
  sign there is no picture at all.
- Surface 13: the table prints the radius -68.7404, the list of aspheres 68.74035. The minus sign is
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
