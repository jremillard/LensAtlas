# US3994573A, example 2: mirror lens for photographing an X-ray screen

- lens: US3994573A/example-2
- source: US3994573A
- example: Example II, in text.md
- type: mirror camera lens
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 214.1
- f_number: 0.57
- wavelength_um: 0.5893
- reading: AI

## Description

A corrector lens, a mangin mirror (a lens with a silvered back) and a thick field flattener take the
picture of an X-ray fluorescent screen on film. The light goes through the corrector lens twice. The
film lies against the flat back of the last glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index and Abbe number are at the sodium D line.

## System

- Object at a distance of 830.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1475.
- Field: not given in the text.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -840.3 | 27 | 1.62004 / 36.3 | corrector lens |
| 2 | sphere | -313.3 | 143.1 | air |  |
| 3 | sphere | -180.1 | 21 | 1.51633 / 64.1 | mangin mirror |
| 4 | sphere | -341 | -21 | mirror | back of the mangin mirror, silvered |
| 5 | sphere | -180.1 | -143.1 | air | surface 3 again |
| 6 | sphere | -313.3 | -27 | 1.62004 / 36.3 | surface 2 again |
| 7 | sphere | -840.3 | -10.9 | air | surface 1 again |
| 8 | sphere | -90 | -20.6 | 1.51633 / 64.1 | field flattener |
| 9 | sphere | -149.2 | -2.6 | air |  |
| 10 | sphere | -93.6 | -12 | 1.71736 / 29.5 |  |
| 11 | sphere | -56 | -36 | 1.51633 / 64.1 |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 214.1 | mm | 0.856 | printed | table |
| f_corrector | focal length of the corrector lens |  | 790 | mm | 4 | printed | text, exchanged between the examples |
| f_mangin | focal length of the mangin mirror |  | 274 | mm | 1 | printed | text, exchanged between the examples |
| f_flattener | focal length of the field flattener |  | 154.2 | mm | 1 | printed | text, exchanged between the examples |

## Printed but not compared

- Magnification: see the notes.
- Spot diagrams and aberration curves: only as figures.

## Notes

- The object distance is not printed. 830.2 mm puts the paraxial image on the flat back of the last
  glass, where the film is taken to be. The scale of the picture is then 1 : 5.25; the patent prints
  1 : 4.67.
- The focal lengths of the parts are printed in the wrong column: the numbers 3.69 f, 1.28 f, 0.72 f
  stand with example 1 and 3.71 f, 1.54 f, 0.83 f with example 2, but the tables give them the other
  way round.
- 1 : 0.57 counts the light inside the last glass, where the film touches it: focal length /
  (1.51633 x 0.57) = 247.7 mm is the diameter of the beam. In example 1 this gives the printed clear
  aperture of the corrector lens. The numerical aperture at the object, 0.1475, follows from it and
  from the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
