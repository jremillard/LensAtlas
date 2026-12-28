# Miniature camera lens, 6 elements, 4.074 mm, f/2.2

- lens: US10871631B2/embodiment-2
- source: US10871631B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.074
- f_number: 2.2
- half_field_deg: 43.91
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.074 mm at f/2.2, with a half field of
43.91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.002 | 0.426 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 6.648 | 0.04 | air | 2 in the patent, asphere |
| 4 | 3.381 | 0.215 | 1.8929 / 20.36 | 3 in the patent, element 2, asphere |
| 5 | 3.012 | 0.33 | air | 4 in the patent, asphere |
| 6 | -4.326 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -14.526 | 0.126 | air | 6 in the patent, asphere |
| 8 | 6.628 | 0.456 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -23.172 | 0.73 | air | 8 in the patent, asphere |
| 10 | 22.996 | 0.747 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.706 | 0.757 | air | 10 in the patent, asphere |
| 12 | -1.707 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.202 | 0.222 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.35959 | 5.8553E-03 | 4.9426E-03 | -1.4296E-02 | 1.4296E-02 | 1.2446E-03 | -8.8724E-03 | 5.8724E-03 |
| 3 | -118.84 | -9.7387E-03 | -8.1507E-03 | 2.2224E-02 | 1.1213E-02 | -1.8549E-03 | -1.1623E-02 | 5.71E-03 |
| 4 | -12.287 | -3.7835E-02 | -1.048E-02 | 2.7718E-02 | 1.6438E-02 | -4.8133E-03 | -8.7924E-03 | 8.1334E-04 |
| 5 | -0.041755 | -4.7719E-02 | -2.9751E-02 | 1.4336E-02 | 1.4433E-02 | -1.4002E-03 | -8.2967E-03 | 4.6377E-03 |
| 6 | 13.497 | 1.9511E-03 | -5.8921E-05 | -6.4982E-03 | -4.6271E-04 | -1.8414E-03 | 1.4126E-03 | 1.2852E-02 |
| 7 | 99.961 | -3.0536E-02 | 5.5038E-02 | 1.4691E-02 | -1.372E-02 | -2.4348E-04 | -3.5545E-04 | 1.5811E-03 |
| 8 | -17.204 | -1.0648E-01 | 4.4296E-02 | 7.0933E-04 | -8.0387E-04 | -1.2265E-04 | -3.3205E-04 | 1.5595E-05 |
| 9 | 220.77 | -6.4993E-02 | 3.4679E-04 | -5.7681E-03 | 4.2344E-03 | 5.3494E-05 | -1.7856E-04 | 1.6716E-04 |
| 10 | 28.246 | -3.5248E-02 | 1.2026E-02 | -3.2427E-03 | -5.0019E-05 | 6.6526E-05 | 1.9633E-05 | -3.4637E-06 |
| 11 | -0.62761 | 2.6062E-02 | 5.8044E-03 | -6.472E-04 | 2.4318E-04 | -3.5408E-05 | -6.1599E-06 | 1.115E-06 |
| 12 | -3.2766 | -2.3952E-02 | 5.8656E-03 | 1.4891E-04 | -6.7414E-05 | -5.8699E-06 | 1.5349E-06 | -7.4835E-08 |
| 13 | 0.42715 | -3.5092E-02 | 3.4044E-03 | -1.5979E-04 | 8.4655E-06 | -5.9756E-06 | 8.2846E-07 | -3.3656E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.074 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.905 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
