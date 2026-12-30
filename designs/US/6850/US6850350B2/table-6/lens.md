# Laser scanning lens, 5 elements, 692.5 mm, f/41

- lens: US6850350B2/table-6
- source: US6850350B2
- example: Second Example (Table 6) in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 692.5
- f_number: 41
- half_field_deg: 22.75
- wavelength_um: 0.405
- reading: AI

## Description

An f-theta lens for a laser plotter by Dainippon Screen, for 405 nm. Five lenses, two cemented pairs
and a single one, write a line of 550 mm. From the patent "Optical scanner".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm.

## System

- Object at infinity.
- Stop: not given. It is the turning mirror in front of surface 1; the patent does not print its
  distance.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -116.07936 | 11.959432 | 1.673489 | element 1 |
| 2 | -42.26902 | 5 | 1.642343 | element 2 |
| 3 | infinity | 14.345617 | air |  |
| 4 | -2431.05107 | 15.857296 | 1.634451 | element 3 |
| 5 | -64.82406 | 7 | 1.711115 | element 4 |
| 6 | -159.27833 | 0.837654 | air |  |
| 7 | -1762.10814 | 10 | 1.657779 | element 5 |
| 8 | -248.7144 | 844.9019 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 692.5 | mm | 2.77 | printed | Second Example (Table 6) in text.md |
| f12 | focal length of the first cemented lens | surfaces 1 to 3 | -198.627 | mm | 0.01 | printed | text below the table, f1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index and Abbe number of the glasses at the d line, as in the table of the patent: lens 1: 1.6398
  / 34.5; lens 2: 1.6223 / 53.2; lens 3: 1.618 / 63.4; lens 4: 1.6727 / 32.1; lens 5: 1.64 / 60.1.
  With the d indices the focal length is 696.5 mm.
- The indices in the prescription are for the laser. Those of the lenses 1 to 4 are printed (N1 to
  N4). The one of lens 5 is not printed; 1.657779 follows from its printed focal length f3 = 439.101
  mm. With it the printed focal length of the whole lens and that of the first cemented lens come
  out to five digits.
- Indices at the ends of the working range: lens 1: 1.67533 at 400 nm, 1.67174 at 410 nm; lens 2:
  1.643353 at 400 nm, 1.641375 at 410 nm; lens 3: 1.635261 at 400 nm, 1.633674 at 410 nm; lens 4:
  1.713245 at 400 nm, 1.709095 at 410 nm.
- The light comes from a turning mirror in front of surface 1. The patent does not print its
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
