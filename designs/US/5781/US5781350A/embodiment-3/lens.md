# Endoscope objective, 5 elements, 1.69 mm, f/5.6

- lens: US5781350A/embodiment-3
- source: US5781350A
- example: Embodiment 3 (Table 3) in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.69
- f_number: 5.6
- half_field_deg: 54
- magnification: -0.14
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.69 mm at f/5.6,
with a half field of 54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 11.9307 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.35 | 1.883 / 40.8 | element 1 |
| 2 | 1.407 | 0.07 | air |  |
| 3 | infinity | 0.02 | air | stop |
| 4 | infinity | 1.27 | 1.7725 / 49.6 | element 2 |
| 5 | -1.158 | 0.05 | air |  |
| 6 | 7.916 | 0.3 | 1.80518 / 25.4 | element 3 |
| 7 | 1.72 | 0.91 | 1.72916 / 54.7 | element 4 |
| 8 | -2.782 | 0.05 | air |  |
| 9 | 2.841 | 0.3 | 1.7555 / 25.1 | element 5 |
| 10 | 1.497 | 0.83 | air |  |
| 11 | infinity | 0.5 | 1.524 / 69 |  |
| 12 | infinity | 1 | 1.53996 / 59.5 |  |
| 13 | infinity | -0.002385705 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.69 | mm | 0.0093 | printed | Embodiment 3 (Table 3) in text.md |
| ih | image height of the chief ray, magnitude | 54 deg | 1.7 | mm | 0.05 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification, -0.14, and no object distance. The object distance was
  calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
