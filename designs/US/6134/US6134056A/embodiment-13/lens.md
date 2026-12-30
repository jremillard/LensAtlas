# Endoscope objective, 2 elements, 1 mm, f/7.0331

- lens: US6134056A/embodiment-13
- source: US6134056A
- example: Embodiment 13 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.0331
- half_field_deg: 69.85
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/7.0331,
with a half field of 69.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.757 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4947 | 1.786 / 45 |  |
| 2 | infinity | 0.008 | air | stop |
| 3 | infinity | 0.9663 | 1.839 / 43 | element 1 |
| 4 | -1.0793 | 0.2971 | air |  |
| 5 | 1.7722 | 0.8843 | 1.513 / 70 | element 2 |
| 6 | infinity | 0.1996 | 1.609 / 60 |  |
| 7 | infinity | 0.1761164 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 13 in text.md |
| ih | image height of the chief ray, magnitude | 69.85 deg | 1.043 | mm | 0.0209 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
