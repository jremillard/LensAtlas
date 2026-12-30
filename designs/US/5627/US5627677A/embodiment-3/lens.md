# Converter lens, 11 elements, 82.56 mm, f/2.87

- lens: US5627677A/embodiment-3
- source: US5627677A
- example: Embodiment 3, in text.md
- type: converter lens
- elements: 11
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 82.56
- f_number: 2.87
- half_field_deg: 14.66
- magnification: -0.08282
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Nikon Corporation from the patent "Rear conversion lens with vibration-reduction
function". It has 11 elements with spherical surfaces only. The focal length is 82.56 mm at f/2.87,
with a half field of 14.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.5876 um.

## System

- Object at a distance of 1077.68 from surface 1.
- Stop: 6.55 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41 | 4.6 | 1.79631 | element 1 |
| 2 | 197.9 | 0.1 | air |  |
| 3 | 21.4 | 4.7 | 1.78797 | element 2 |
| 4 | 32.6 | 1 | air |  |
| 5 | 51 | 1.1 | 1.74 | element 3 |
| 6 | 16.2 | 13.1 | air |  |
| 7 | -16.5 | 1.3 | 1.74 | element 4 |
| 8 | -100 | 5.4 | 1.74443 | element 5 |
| 9 | -20.64 | 0.1 | air |  |
| 10 | 204.3 | 3.45 | 1.79631 | element 6 |
| 11 | -49.652 | 1 | air |  |
| 12 | 133.224 | 2.5 | 1.59507 | element 7 |
| 13 | -51.185 | 0.5 | air |  |
| 14 | -190.941 | 1 | 1.84042 | element 8 |
| 15 | 24.05 | 0.5 | air |  |
| 16 | 27.742 | 4 | 1.59507 | element 9 |
| 17 | -109.987 | 1.5 | air |  |
| 18 | -31.5 | 1 | 1.84042 | element 10 |
| 19 | 2854.3 | 0.1 | air |  |
| 20 | 37.807 | 2.5 | 1.53172 | element 11 |
| 21 | 111.841 | 50.8527 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.56 | mm | 0.33 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.015 | mm | 0.176 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.08282, like the distance of the
  image.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
