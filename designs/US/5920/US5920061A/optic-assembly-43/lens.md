# Lens for a bar code reader, 3 elements, 16 mm, f/11

- lens: US5920061A/optic-assembly-43
- source: US5920061A
- example: Paragraphs 30 to 41 in text.md
- type: reading lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16
- f_number: 11
- half_field_deg: 10
- wavelength_um: 0.5461
- reading: AI

## Description

The camera lens of a hand-held reader for dense bar codes and matrix codes by Metanetics. It sees a
field of 24 x 18 mm at 89 mm. It is a triplet with the aperture between the first two lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at a distance of 89 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3706 | 2.5 | 1.622861 | element 1 |
| 2 | -10.73255 | 0.2 | air |  |
| 3 | infinity | 0.2 | air | pinhole of 1.6 mm, stop |
| 4 | -5.95337 | 1 | 1.60718 | element 2 |
| 5 | 3.66508 | 2.97 | air |  |
| 6 | 10.84633 | 2 | 1.622861 | element 3 |
| 7 | -19.89762 | 10.35 | air |  |
| 8 | infinity | 0.6 | 1.518721 | protective plate of the sensor |
| 9 | infinity | 1.31 | air | to the sensor |

Materials are the refractive index printed in the patent. The glass names are in the notes.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.05 | printed | Paragraphs 30 to 41 in text.md |
| bf | paraxial image distance from the last surface |  | 1.31 | mm | 0.12 | printed | Paragraphs 30 to 41 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Glasses: SK16, F5, SK16 (Schott) and a plate of BK7. The indices are those of green light (e line,
  546 nm).
- The field is 16 x 12 degrees; the half diagonal is 10 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
