# Concentric eyepiece with two half mirrors, 40 mm, field 120 degrees

- lens: US6008947A/example-1
- source: US6008947A
- example: Example 1, in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 6.7
- half_field_deg: 60
- wavelength_um: 0.4861, 0.5876, 0.6563
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus, which also works as a camera lens. Its heart
is a thick glass shell with two almost concentric faces that are both half mirrors: the light passes
the first, is thrown back by the second, then by the first, and leaves through the second. The
folded way makes it short, and the common center gives a very wide field with a flat picture. A
positive meniscus lens is cemented to its front. The table runs from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. It is negative where the light runs back between
  the two half mirrors.
- Refractive index and Abbe number are at the d line.

## System

- Object at infinity.
- Stop: 17.785 in front of surface 1.
- Entrance pupil diameter 6.
- Half field: 60 degrees.
- Wavelengths: 0.4861, 0.5876 and 0.6563 um. The main one is 0.5876 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -104.0275 | 18 | 1.4870/70.4 |  |
| 2 | sphere | -92.3647 | 16 | 1.4880/69.7 |  |
| 3 | sphere | -69.1938 | -16 | mirror | half mirror |
| 4 | sphere | -92.3647 | 16 | mirror | half mirror |
| 5 | sphere | -69.1938 | 16.308 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are given as index and Abbe number at the d line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.05 | printed | text.md, paragraph on Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye. The object at infinity is the virtual picture.
- The two half mirrors are the faces of the glass shell that the light meets twice; the table lists
  each meeting as a surface of its own.
- Check: the parallel light of the eye is sharp on the display within 0.01 mm on the axis and within
  1.5 mm for fields up to 42 degrees.
- The text has the data of examples 1 and 2 in the other order: it gives the ratio 0.039 of the
  focal lengths and 120 degrees with 6 mm for example 2, but the table with the ratio 0.0388 is that
  of example 1. The ratio 0.208 that the text gives for example 1 fits no table; example 2 has
  0.152. Field and pupil are taken by this ratio.
- The table was read by an AI from the text of the patent and traced before it was taken.
