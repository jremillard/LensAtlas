# Laser scanning lens, 5 elements, 700 mm, f/29.17

- lens: US6850350B2/table-14
- source: US6850350B2
- example: Table 14 in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 700
- f_number: 29.17
- half_field_deg: 22.5
- wavelength_um: 0.785
- reading: AI

## Description

An f-theta lens for a laser plotter by Dainippon Screen, for 785 nm. Five lenses, two cemented pairs
and a single one, write a line of 550 mm. From the patent "Optical scanner".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 785 nm.

## System

- Object at infinity.
- Stop: not given. It is the turning mirror in front of surface 1; the patent does not print its
  distance.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -130.39786 | 11.18342 | 1.684118 | element 1 |
| 2 | -40.73911 | 3 | 1.688053 | element 2 |
| 3 | 1897.68569 | 10.544729 | air |  |
| 4 | -838.95467 | 26.771852 | 1.688053 | element 3 |
| 5 | -45.27285 | 3 | 1.684118 | element 4 |
| 6 | -215.77159 | 0.5 | air |  |
| 7 | 10350.02614 | 10 | 1.640171 | element 5 |
| 8 | -197.92456 | 866.9678 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 700 | mm | 2.8 | printed | Table 14 in text.md |
| f12 | focal length of the first cemented lens | surfaces 1 to 3 | -174.673 | mm | 0.01 | printed | text below the table, f1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index and Abbe number of the glasses at the d line, as in the table of the patent: lens 1: 1.69895
  / 30.1; lens 2: 1.6968 / 55.5; lens 3: 1.6968 / 55.5; lens 4: 1.69895 / 30.1; lens 5: 1.6485 / 53.
  With the d indices the focal length is 702.8 mm.
- The indices in the prescription are for the laser. Those of the lenses 1 to 4 are printed (N1 to
  N4). The one of lens 5 is not printed; 1.640171 follows from its printed focal length f3 = 303.486
  mm. With it the printed focal length of the whole lens and that of the first cemented lens come
  out to five digits.
- Indices at the ends of the working range: lens 1: 1.684866 at 770 nm, 1.683409 at 800 nm; lens 2:
  1.688526 at 770 nm, 1.687599 at 800 nm; lens 3: 1.688526 at 770 nm, 1.687599 at 800 nm; lens 4:
  1.684866 at 770 nm, 1.683409 at 800 nm.
- The light comes from a turning mirror in front of surface 1. The patent does not print its
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
