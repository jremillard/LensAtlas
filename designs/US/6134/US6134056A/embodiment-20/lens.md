# Endoscope objective, 3 elements, 1 mm, f/3.92

- lens: US6134056A/embodiment-20
- source: US6134056A
- example: Embodiment 20 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.92
- half_field_deg: 56.45
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/3.92,
with a half field of 56.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 13.118 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2915 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.102 | air |  |
| 3 | -1.9878 | 0.5186 | 1.883 / 40.78 | element 1 |
| 4 | infinity | 0.0437 | air |  |
| 5 | infinity | 0.6618 | 1.514 / 75 | element 2, stop |
| 6 | -0.8693 | 0.0729 | air |  |
| 7 | 1.769 | 0.6301 | 1.883 / 40.78 | element 3 |
| 8 | infinity | 0.3037 | air |  |
| 9 | infinity | 1.1342 | 1.51633 / 64.15 |  |
| 10 | infinity | 7.33208e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 20 in text.md |
| ih | image height of the chief ray, magnitude | 56.45 deg | 0.773 | mm | 0.0155 | printed | Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints f = 1.090. The table gives 1.0001, all other embodiments have f = 1,
  and the image height and D23/f = 0.073 fit f = 1; so 1.090 is read as a misprint.
- The text of the patent labels the flat surface 8 with the number 9.
- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
