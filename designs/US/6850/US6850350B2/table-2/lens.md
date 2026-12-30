# Laser scanning lens, 5 elements, 693.5 mm, f/41

- lens: US6850350B2/table-2
- source: US6850350B2
- example: First Example (Table 2) in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 693.5
- f_number: 41
- half_field_deg: 22.72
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
- Half field: 22.72 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -120.4 | 9.8 | 1.657577 | element 1 |
| 2 | -46.75 | 5 | 1.625521 | element 2 |
| 3 | infinity | 17.4 | air |  |
| 4 | -2150 | 15.3 | 1.618444 | element 3 |
| 5 | -66.64 | 7 | 1.682559 | element 4 |
| 6 | -181 | 0.5 | air |  |
| 7 | -1172 | 10 | 1.670322 | element 5 |
| 8 | -214.7 | 844.9499 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 693.5 | mm | 2.77 | printed | First Example (Table 2) in text.md |
| f12 | focal length of the first cemented lens | surfaces 1 to 3 | -210.359 | mm | 0.01 | printed | text below the table, f1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index and Abbe number of the glasses at the d line, as in the table of the patent: lens 1: 1.62588
  / 35.7; lens 2: 1.60738 / 56.8; lens 3: 1.603 / 65.5; lens 4: 1.64769 / 33.8; lens 5: 1.6516 /
  58.5. With the d indices the focal length is 696.6 mm.
- The indices in the prescription are for the laser. Those of the lenses 1 to 4 are printed (N1 to
  N4). The one of lens 5 is not printed; 1.670322 follows from its printed focal length f3 = 390.491
  mm. With it the printed focal length of the whole lens and that of the first cemented lens come
  out to five digits.
- Indices at the ends of the working range: lens 1: 1.659306 at 400 nm, 1.655935 at 410 nm; lens 2:
  1.626421 at 400 nm, 1.624657 at 410 nm; lens 3: 1.6192 at 400 nm, 1.617718 at 410 nm; lens 4:
  1.684471 at 400 nm, 1.680743 at 410 nm.
- The light comes from a turning mirror in front of surface 1. The patent does not print its
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
