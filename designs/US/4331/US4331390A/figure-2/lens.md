# Catadioptric telescope of one piece of glass with one common center, figure 2

- lens: US4331390A/figure-2
- source: US4331390A
- example: Figure 2, in text.md
- type: telescope, mirrors and lenses
- elements: 1
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.3943
- f_number: 0.9
- half_field_deg: 25
- wavelength_um: 0.6328
- reading: AI

## Description

A telescope of a single thick piece of fused silica by Perkin-Elmer. The light enters through the
hollow front, is reflected at the back and comes to a focus just in front of the glass. All surfaces
have the same center, and the stop lies there, so the lens works the same in every direction. The
picture is curved too.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index as the patent prints it.
- The patent gives no unit of length. Mm are used here.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 6.0.
- Half field: 25 degrees.
- Image: surface 5, sphere with the radius -5.3941.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6 | air | stop, at the center of curvature |
| 2 | sphere | -6 | 10.9827 | 1.457 | fused silica |
| 3 | sphere | -16.9827 | -10.9827 | mirror | mirror on the back of the glass |
| 4 | sphere | -6 | -0.6059 | air |  |
| 5 | sphere | -5.3941 |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3943 | mm | 0.0216 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: the text names F/0.6 for this table, but focal length and aperture give F/0.9, which the
  text names for the same figure elsewhere.
- The image is a sphere around the same center: its radius was calculated from the distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
