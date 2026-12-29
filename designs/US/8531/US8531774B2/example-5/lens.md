# Viewfinder eyepiece, 3 lenses, 25.1 to 26.1 mm

- lens: US8531774B2/example-5
- source: US8531774B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 25.114 to 26.052
- half_field_deg: 13.03 to 13.36
- object_field_mm: 6
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of an electronic viewfinder by Yuki Kubota for Olympus. The eye looks through three
plastic lenses at a small display, which seems to be far away and much larger. The middle lens moves
to adapt the viewfinder to the user's eyesight, the dioptre setting. It is a good test of a stop
outside the lens, of aspheres with a conic constant and of an object that touches the first surface.
Its printed data has doubtful aspheres, see the notes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Light goes from the display to the eye, from left to right.

## System

- Object: the display, in contact with surface 1. The largest object height is 6.
- Stop: surface 11, the virtual stop where the pupil of the eye is. It is the last surface.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 6. The patent prints the full angle at the eye.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: virtual. The light leaves nearly parallel. There is no image plane.

| position | dioptre | d4 | d6 | focal length | full angle at the eye (deg) |
|---|---|---|---|---|---|
| minus1 | -1 | 15.17168 | 1.0822 | 25.5988 | 26.37 |
| plus1 | +1 | 14.56704 | 1.68683 | 25.114 | 26.71 |
| minus3 | -3 | 15.76566 | 0.48822 | 26.052 | 26.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.51633 / 64.14 | cover glass of the display |
| 2 | infinity | 1.9149 | air |  |
| 3 | -40.4324 | 2.7101 | 1.5311 / 55.91 | element 1 |
| 4 | -13.7943 | d4 | air | asphere |
| 5 | -8.4978 | 1.8 | 1.58423 / 30.49 | element 2, asphere |
| 6 | -31.9916 | d6 | air | asphere |
| 7 | 19.2843 | 4.7108 | 1.5311 / 55.91 | element 3, asphere |
| 8 | -12.3869 | 0.5 | air | asphere |
| 9 | infinity | 1 | 1.51633 / 64.14 | window |
| 10 | infinity | 10.63 | air |  |
| 11 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 30.5132 | 1.78E-04 | 1.8101E-06 | 0 | 0 |
| 5 | 0.4498 | 4.3954E-05 | 6.1075E-06 | 3.7898E-08 | 2.6573E-09 |
| 6 | 3.1461 | 9.7513E-05 | 3.2423E-06 | 0 | 0 |
| 7 | 1.8798 | -6.4692E-05 | 1.3465E-07 | 0 | 0 |
| 8 | -1.1552 | 7.6612E-05 | 1.8352E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_minus1 | focal length of the whole system | position minus1 | 25.5988 | mm | 0.102 | printed | TABLE-US-00005, Data Set 1 |
| f_plus1 | focal length of the whole system | position plus1 | 25.114 | mm | 0.1 | printed | TABLE-US-00005, Data Set 1 |
| f_minus3 | focal length of the whole system | position minus3 | 26.052 | mm | 0.104 | printed | TABLE-US-00005, Data Set 1 |
| f_element1 | focal length of element 1 in air |  | 25.5988 | mm | 0.205 | printed | TABLE-US-00005, Data Set 2 |
| f_element2 | focal length of element 2 in air |  | 25.114 | mm | 0.201 | printed | TABLE-US-00005, Data Set 2 |
| f_element3 | focal length of element 3 in air |  | 26.0521 | mm | 0.208 | printed | TABLE-US-00005, Data Set 2 |
| dioptre_minus1 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position minus1 | -1 | 1/m | 0.1 | printed | TABLE-US-00005, Variable Separation Data |
| dioptre_plus1 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position plus1 | 1 | 1/m | 0.1 | printed | TABLE-US-00005, Variable Separation Data |
| dioptre_minus3 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position minus3 | -3 | 1/m | 0.1 | printed | TABLE-US-00005, Variable Separation Data |
| angle_minus1 | twice the angle to the axis, at the stop, of the real ray from object height 6 through the center of the stop | position minus1, 0.5876 um | 26.37 | degrees | 0.527 | printed | TABLE-US-00005, Data Set 1 |
| angle_plus1 | twice the angle to the axis, at the stop, of the real ray from object height 6 through the center of the stop | position plus1, 0.5876 um | 26.71 | degrees | 0.534 | printed | TABLE-US-00005, Data Set 1 |
| angle_minus3 | twice the angle to the axis, at the stop, of the real ray from object height 6 through the center of the stop | position minus3, 0.5876 um | 26.05 | degrees | 0.521 | printed | TABLE-US-00005, Data Set 1 |

## Printed but not compared

- Full length: it follows from the table by adding.
- The values of the conditions in the patent claims: they follow from the numbers above.
- The aberration plots: not read. See the PDF.

## Notes

- An AI read the table from the patent text and compared every number with the PDF.
- The patent gives the dioptre as a whole number. The tolerance of 0.1 is a choice.
- `f_element1` to `f_element3` are doubtful: the patent repeats the focal lengths of the whole
  system here. The table gives 38.08, -20.38 and 14.97. That fits the patent's own list of
  conditions, where these are 1.488, -0.796 and 0.585 times the focal length of the system.
- The aspheric data is doubtful. K of surface 4 is 30.5132. With its radius the surface then ends
  2.46 mm from the axis, and no ray from the edge of the display gets through it to the center of
  the stop. The focal lengths do not depend on it. The PDF has the same numbers.
- Examples 3, 4 and 7 of the patent are left out. The printed focal lengths do not follow from their
  tables.
- Stephen Remillard goes through this patent in the video "Electronic Viewfinder Eyepiece Design: A
  Patent Study", https://www.youtube.com/watch?v=fstWuFFg4k8. It shows results for example 7 only,
  so no value here is from it.
