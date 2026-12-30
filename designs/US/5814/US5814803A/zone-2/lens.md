# Bar code reader lens with four focal lengths, zone 2, 28.087 mm

- lens: US5814803A/zone-2
- source: US5814803A
- example: Zone 2 in text.md
- type: bar code reader lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.087
- wavelength_um: 0.5876
- reading: AI

## Description

One of the four ring zones of a plastic lens for a bar code reader by Spectra-Physics. Each zone has
its own front face and its own focal length, so the reader sees a sharp picture of the code at four
distances without moving anything. The back face is one sphere for all zones. This file holds zone
2, the ring from 5.4 to 8.1 mm from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say to which wavelength the index belongs.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 76.2 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 16.23.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.64043 | 16.533 | 1.59453 | front face, asphere |
| 2 | -84.967 | 34.83454 | air | back face |

Materials are the refractive index.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.212117 | 4.823852E-04 | -4.101818E-07 | 3.891872E-09 | -1.945451E-11 | -5.040134E-14 | -6.846745E-17 | 4.655883E-19 | 7.854166E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.087 | mm | 0.01 | printed | Effective Focal Length of Zone 2, text.md |
| image_distance | paraxial distance of the image from surface 2 | object at 76.2 mm | 34.85272 | mm | 0.4 | printed | distance from the lens to the imager, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the thickness of the lens. The printed focal lengths of the zones 1, 2
  and 3 each give the same one, 16.533 mm, to three digits. With it the printed distances of best
  focus and the printed distance of 34.853 mm to the sensor agree as well.
- The base radius of 84.967 mm in the text is the back face; it is curved outward.
- Zone 4 is left out: with the same thickness its table gives 35.525 mm, and 35.2546 is printed. Its
  first aspheric term, 1.1298197, has one digit more than the others and is probably misprinted.
- US5770847A has the same text.
- The table was read by an AI from the text of the patent and traced before it was taken.
