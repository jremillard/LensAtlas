# Eyepiece for a thermal imager, 45.5 mm, F/2.94, germanium and zinc selenide

- lens: US4398786A/eyepiece
- source: US4398786A
- example: Surfaces 0 to 6 of table I, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.5
- half_field_deg: 23.15
- wavelength_um: 10
- reading: AI

## Description

An eyepiece for heat radiation of 8.5 to 11.5 um, by Barr & Stroud. It makes parallel light for the
scanner of a thermal imager from the picture in front of it. Three lenses, two of germanium and one
of zinc selenide. The table runs from the pupil to the picture. From the patent "Collimation lens
system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is for 10 um at 20 °C, from table III.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 15.5.
- Half field: 23.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 46.63 | air | stop |
| 2 | -254.02 | 8.05 | 4.003 / 1182 |  |
| 3 | -117.35 | 30.3 | air |  |
| 4 | 54.61 | 22.91 | 4.003 / 1182 |  |
| 5 | 38.1 | 12.92 | air |  |
| 6 | 113.54 | 3.5 | 2.407 / 77 |  |
| 7 | infinity | 0.5395721 | air |  |

Materials are index / V-value for 8.5 to 11.5 um. 4.003 is germanium, 2.407 zinc selenide, 2.492 the
glass BS1 (As/Se/Ge).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.5 | mm | 0.2 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints a maximum field angle of 46.3 degrees at the pupil. It is taken as the
  full angle.
- The first row of the table is the exit pupil of the eyepiece. It is the stop here.
- The table was read by an AI from the text of the patent and traced before it was taken.
