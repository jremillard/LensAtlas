# Lens for a bar code reader, 4 elements, 8 mm, f/9

- lens: US5992753A/optic-assembly-43
- source: US5992753A
- example: Paragraphs 45 to 56 in text.md
- type: reading lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8
- f_number: 9
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: AI

## Description

The wide-angle camera lens of a hand-held reader for bar codes and matrix codes by Metanetics. It
sees a field of 82 x 62 mm at 140 mm. The two halves on both sides of the aperture each have a
negative and a positive lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 140 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.093 | 0.529 | 1.6727 | element 1 |
| 2 | 3.635 | 0.609 | air |  |
| 3 | 6.995 | 2.389 | 1.8554 | element 2 |
| 4 | -5.834 | 1.714 | air |  |
| 5 | infinity | 2.114 | air | pinhole of 1.171 mm, stop |
| 6 | -25.116 | 0.599 | 1.78472 | element 3 |
| 7 | 5.834 | 0.366 | air |  |
| 8 | 13.499 | 2.482 | 1.6405 | element 4 |
| 9 | -4.325 | 7.27 | air |  |
| 10 | infinity | 0.6 | 1.51289 | protective plate of the sensor |
| 11 | infinity | 1.31 | air | to the sensor |

Materials are the refractive index printed in the patent. The glass names are in the notes.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.05 | printed | Paragraphs 45 to 56 in text.md |
| bf | paraxial image distance from the last surface |  | 1.31 | mm | 0.12 | printed | Paragraphs 45 to 56 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all radii without a sign and says convex or concave for each face. The signs
  here follow from that.
- Glasses: SF5 (Schott), RAFD13 (Hoya), SF11, LAK21 (Schott) and a plate of BK7. The indices of the
  four lenses are for the d line, that of BK7 is printed as 1.51289.
- The half field is the diagonal of the printed picture of 4.8 x 3.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
