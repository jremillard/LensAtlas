# Night vision objective, 60 degrees, F/1.31

- lens: US5508846A/embodiment-1
- source: US5508846A
- example: Embodiment 1
- type: infrared lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.6501
- f_number: 1.3121
- half_field_deg: 30
- wavelength_um: 0.72127
- reading: AI

## Description

A fast objective for night vision goggles with a wide field of 60 degrees. It works in the deep red
and near infrared and forms its image behind the glass window of the image intensifier tube. Three
of its surfaces are aspheric. From the US Army.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 721.27 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter 16.5.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.8065 | 2.3682 | 1.687598 | SF15 |
| 2 | -20.5702 | 0.1 | air | asphere |
| 3 | 27.9826 | 2.2703 | 1.725042 | BaSF54 |
| 4 | 54.9 | 1.3072 | 1.715941 | SF53 |
| 5 | 74.37654 | 1.0171 | air | asphere |
| 6 | infinity | 0.9206 | air | stop |
| 7 | -41.4933 | 1.3 | 1.727984 | SF54 |
| 8 | 20.8195 | 6.3 | 1.778378 | LaSK02 (Ohara) |
| 9 | -25.5478 | 0.1 | air |  |
| 10 | 118.3377 | 8.3371 | 1.712596 | LaK10, asphere |
| 11 | -19.6293 | 0.1 | air |  |
| 12 | -63.579 | 2.1617 | 1.727240 | SF3 |
| 13 | 16.2292 | 6.3956 | 1.712596 | LaK10 |
| 14 | 438.3341 | 3.9222 | air |  |
| 15 | -12.5848 | 1.3 | 1.662425 | SF5 |
| 16 | -384.9873 | 0.6 | air |  |
| 17 | infinity | 4.5 | 1.483772 | FK5, window of the image tube |

Materials are the index alone. The glass names are in the remarks.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 7.8253E-06 | -1.11153E-08 | 2.15123E-10 | -2.38797E-13 |
| 5 | 0 | 5.67052E-05 | 1.78798E-07 | 6.8483E-10 | 3.50347E-11 |
| 10 | 0 | -2.902E-06 | -1.79986E-08 | 7.54531E-10 | -2.98986E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.6501 | mm | 0.0866 | printed | table of the first-order data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed for 721.27 nm, the reference wavelength, and for six other wavelengths,
  see [text.md](../text.md).
- The pupil is printed 4.5458 mm behind the first surface.
- The image is on the inner side of the window of the image tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
