# Catadioptric telescope of a lens and a mirror with one common center, F/0.8, figure 7

- lens: US4331390A/figure-7
- source: US4331390A
- example: Figure 7, in text.md
- type: telescope, mirrors and lenses
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.0755
- f_number: 0.83
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope of a thick bent lens and a mirror by Perkin-Elmer. All surfaces have the same center,
and the stop lies there, so it works the same in every direction. The light passes the lens twice
and comes to a focus just in front of it, on a curved picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index as the patent prints it.
- The patent gives no unit of length. Mm are used here.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 11.0.
- Half field: 17.5 degrees.
- Image: surface 7, sphere with the radius -9.0757.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop, at the center of curvature |
| 2 | sphere | -10 | 8.8354 | 1.5168 | BK7 |
| 3 | sphere | -18.8354 | 6.733 | air |  |
| 4 | sphere | -25.5684 | -6.733 | mirror | mirror |
| 5 | sphere | -18.8354 | -8.8354 | 1.5168 | BK7, way back |
| 6 | sphere | -10 | -0.9243 | air |  |
| 7 | sphere | -9.0757 |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.0755 | mm | 0.0363 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image is a sphere around the same center: its radius was calculated from the distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
