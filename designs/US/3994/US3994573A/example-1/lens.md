# US3994573A, example 1: mirror lens for photographing an X-ray screen

- lens: US3994573A/example-1
- source: US3994573A
- example: Example I, in text.md
- type: mirror camera lens
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.0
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

- Object at a distance of 418.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1371.
- Field: not given in the text.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -501.9 | 13.3 | 1.62004 / 36.3 | corrector lens |
| 2 | sphere | -163.4 | 60.2 | air |  |
| 3 | sphere | -88.6 | 10.7 | 1.51633 / 64.1 | mangin mirror |
| 4 | sphere | -176.3 | -10.7 | mirror | back of the mangin mirror, silvered |
| 5 | sphere | -88.6 | -60.2 | air | surface 3 again |
| 6 | sphere | -163.4 | -13.3 | 1.62004 / 36.3 | surface 2 again |
| 7 | sphere | -501.9 | -16.1 | air | surface 1 again |
| 8 | sphere | -52.3 | -10.5 | 1.51633 / 64.1 | field flattener |
| 9 | sphere | -112.3 | -1.3 | air |  |
| 10 | sphere | -52.2 | -7.8 | 1.78472 / 25.7 |  |
| 11 | sphere | -30.1 | -22.3 | 1.51633 / 64.1 |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table |
| f_mangin | focal length of the mangin mirror |  | 154 | mm | 1 | printed | text, exchanged between the examples |
| f_flattener | focal length of the field flattener |  | 83 | mm | 1 | printed | text, exchanged between the examples |

## Printed but not compared

- Magnification: see the notes.
- Spot diagrams and aberration curves: only as figures.

## Notes

- The object distance is not printed. 418.1 mm puts the paraxial image on the flat back of the last
  glass, where the film is taken to be. The scale of the picture is then 1 : 5.28; the patent prints
  1 : 4.56.
- The focal lengths of the parts are printed in the wrong column: the numbers 3.69 f, 1.28 f, 0.72 f
  stand with example 1 and 3.71 f, 1.54 f, 0.83 f with example 2, but the tables give them the other
  way round. The corrector lens of this example has 3.85 f, not the 3.71 f of the other column.
- 1 : 0.57 counts the light inside the last glass, where the film touches it: focal length /
  (1.51633 x 0.57) = 115.7 mm is the diameter of the beam, the printed clear aperture of the
  corrector lens (116 mm). The numerical aperture at the object, 0.1371, follows from it and from
  the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
