# Concentric eyepiece with two half mirrors, 40 mm, field 90 degrees

- lens: US6008947A/example-6
- source: US6008947A
- example: Example 6, in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 6.7
- half_field_deg: 45
- wavelength_um: 0.4861, 0.5876, 0.6563
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus, which also works as a camera lens. Its heart
is a thick glass shell with two almost concentric faces that are both half mirrors: the light passes
the first, is thrown back by the second, then by the first, and leaves through the second. The
folded way makes it short, and the common center gives a very wide field with a flat picture. A weak
positive meniscus lens stands behind it. The table runs from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. It is negative where the light runs back between
  the two half mirrors.
- Refractive index and Abbe number are at the d line.

## System

- Object at infinity.
- Stop: 28.053 in front of surface 1.
- Entrance pupil diameter 6.
- Half field: 45 degrees.
- Wavelengths: 0.4861, 0.5876 and 0.6563 um. The main one is 0.5876 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -53.8255 | 18.051 | 1.5421/53.2 |  |
| 2 | sphere | -55.3799 | -18.051 | mirror | half mirror |
| 3 | sphere | -53.8255 | 18.051 | mirror | half mirror |
| 4 | sphere | -55.3799 | 0.1 | air |  |
| 5 | sphere | -93.2945 | 6.473 | 1.4870/70.4 |  |
| 6 | sphere | -80.7336 | 5.13 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given as index and Abbe number at the d line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.05 | printed | text.md, paragraph on Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye. The object at infinity is the virtual picture.
- The two half mirrors are the faces of the glass shell that the light meets twice; the table lists
  each meeting as a surface of its own.
- Check: the parallel light of the eye is sharp on the display within 0.01 mm on the axis and within
  0.1 mm for fields up to 31 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
