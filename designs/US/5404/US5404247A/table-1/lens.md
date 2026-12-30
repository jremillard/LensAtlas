# Laser scanning lens, 7 elements, 250 mm, f/10

- lens: US5404247A/table-1
- source: US5404247A
- example: Table I in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 250
- f_number: 10
- half_field_deg: 11.5
- wavelength_um: 0.5145
- reading: AI

## Description

A laser scanning lens by International Business Machines Corporation from the patent "Telecentric
and achromatic f-theta scan lens system and method of use". It has 7 elements with spherical
surfaces only. The focal length is 250 mm at f/10, with a half field of 11.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 514.5 nm.

## System

- Object at infinity.
- Stop: 148.5 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -98.6 | 20 | 1.61072 | Schott F5, element 1 |
| 2 | -173.44 | 0.5 | air |  |
| 3 | -4068.6 | 15 | 1.60732 | Schott PSK52, element 2 |
| 4 | 442.18 | 6 | air |  |
| 5 | 2384.4 | 22 | 1.61199 | Schott BAF4, element 3 |
| 6 | 315.7 | 10 | air |  |
| 7 | -989.38 | 30 | 1.71908 | Schott LAK8, element 4 |
| 8 | -233.54 | 2.5 | air |  |
| 9 | 282.21 | 40 | 1.71908 | Schott LAK8, element 5 |
| 10 | -233.54 | 21.69 | air |  |
| 11 | 289.87 | 40 | 1.71908 | Schott LAK8, element 6 |
| 12 | -289.87 | 2.5 | air |  |
| 13 | -233.54 | 20 | 1.7286 | Schott SF1, element 7 |
| 14 | 205.98 | 50 | air |  |
| 15 | infinity | 40 | 1.52049 | beam splitter, Schott BK7, drawn as a plate |
| 16 | infinity | 160.9575 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 250 | mm | 1 | printed | Table I in text.md |
| h_0p5deg | image height of the chief ray at the paraxial focus | field 0.5 degrees | 2.18168 | mm | 0.004 | printed | Table II in text.md |
| h_2p5deg | image height of the chief ray at the paraxial focus | field 2.5 degrees | 10.9062 | mm | 0.004 | printed | Table II in text.md |
| h_5p5deg | image height of the chief ray at the paraxial focus | field 5.5 degrees | 23.97413 | mm | 0.004 | printed | Table II in text.md |
| h_8p5deg | image height of the chief ray at the paraxial focus | field 8.5 degrees | 36.99684 | mm | 0.004 | printed | Table II in text.md |
| h_10p5deg | image height of the chief ray at the paraxial focus | field 10.5 degrees | 45.63639 | mm | 0.004 | printed | Table II in text.md |
| h_11p5deg | image height of the chief ray at the paraxial focus | field 11.5 degrees | 49.93677 | mm | 0.004 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (galvanometer), 148.500 mm in front of the first lens. The light
  goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints only glass names. The indices here are those of these glasses at the argon line
  514.5 nm, from the catalog; PSK52 (1.6031 / 65.4) is calculated from its catalog index and Abbe
  number. The focal length is 250.02, 249.99 and 250.01 mm at 488, 514.5 and 532 nm, and the focus
  stays within 0.07 mm: the lens is corrected for these colors as the patent says.
- The beam splitter behind the lens has 40 mm of BK7 in all. Its distance from the lens is not
  printed; 50 mm is taken, which changes neither the focal length nor the image heights.
- The image height at 10.5 degrees follows to 0.002 mm, all others to 0.003 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
