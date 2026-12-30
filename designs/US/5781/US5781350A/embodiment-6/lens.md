# Endoscope objective, 5 elements, 1.77 mm, f/5.6

- lens: US5781350A/embodiment-6
- source: US5781350A
- example: Embodiment 6 (Table 6) in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.77
- f_number: 5.6
- half_field_deg: 49.9
- magnification: -0.148
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.77 mm at f/5.6,
with a half field of 49.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 12.0683 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.55 | 1.883 / 40.8 | element 1 |
| 2 | 1.892 | 0.05 | air |  |
| 3 | infinity | 0.02 | air | stop |
| 4 | infinity | 1.33 | 1.7725 / 49.6 | element 2 |
| 5 | -1.122 | 0.05 | air |  |
| 6 | 20.684 | 0.3 | 1.80518 / 25.4 | element 3 |
| 7 | 1.418 | 0.65 | 1.72916 / 54.7 | element 4 |
| 8 | -29.304 | 0.05 | air |  |
| 9 | 1.647 | 0.48 | 1.7552 / 27.5 | element 5 |
| 10 | 1.419 | 0.7 | air |  |
| 11 | infinity | 0.5 | 1.524 / 69 |  |
| 12 | infinity | 1 | 1.53996 / 59.5 |  |
| 13 | infinity | 0.003854172 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.0097 | printed | Embodiment 6 (Table 6) in text.md |
| ih | image height of the chief ray, magnitude | 49.9 deg | 1.6 | mm | 0.05 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification, -0.148, and no object distance. The object distance was
  calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
