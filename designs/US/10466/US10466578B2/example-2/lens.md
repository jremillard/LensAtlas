# Projection system with a convex mirror in front, 17 lenses, f/2

- lens: US10466578B2/example-2
- source: US10466578B2
- example: Example 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 69.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projector lens by Fujifilm from the patent "Projection optical system and projection
display device". A convex aspheric mirror nearest the screen turns the light back into 17 lenses,
which make a real image inside and then a second one on the display. The half field angle is 69.45
degrees. 5 surfaces are aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 127.201 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm as (x, y): (0, 113), (0, 227), (0, 339.3).
- Image: the display, at the last thickness behind the last surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 20.397 | -4.3087 | mirror |  |
| 2 | even asphere | -42.4875 | -0.6542 | 1.53158 / 55.08 |  |
| 3 | even asphere | -2.7105 | -4.0918 | air |  |
| 4 | sphere | 3.0187 | -3.193 | 1.7552 / 27.51 |  |
| 5 | sphere | 7.1712 | -0.7684 | air |  |
| 6 | sphere | -23.4501 | -2.1806 | 1.89286 / 20.36 |  |
| 7 | sphere | 8.8576 | -1.2928 | air |  |
| 8 | sphere | -11.3669 | -1.9481 | 1.6516 / 58.55 |  |
| 9 | sphere | 5.6287 | -0.2452 | 1.84666 / 23.78 |  |
| 10 | sphere | -5.1213 | -2.589 | 1.53775 / 74.70 |  |
| 11 | sphere | 7.7706 | -1.6028 | air |  |
| 12 | even asphere | 5.4179 | -0.7847 | 1.51007 / 56.24 |  |
| 13 | even asphere | 4.1515 | -3.3592 | air |  |
| 14 | sphere | -7.5923 | -2.5191 | 1.801 / 34.97 |  |
| 15 | sphere | -315.2503 | -3.8407 | air |  |
| 16 | sphere | 5.4932 | -0.4326 | 1.58267 / 46.42 |  |
| 17 | sphere | -7.8838 | -2.461 | air |  |
| 18 | sphere | -42.5278 | -2.2898 | 1.788 / 47.37 |  |
| 19 | sphere | 7.7059 | -5.6796 | air |  |
| 20 | sphere | -8.4141 | -2.142 | 1.804 / 46.58 |  |
| 21 | sphere | 6.9473 | -0.2542 | 1.84666 / 23.78 |  |
| 22 | sphere | 48.9831 | -2.458 | air |  |
| 23 | sphere | -2.454 | -0.4287 | 1.69895 / 30.13 |  |
| 24 | sphere | -1.9513 | -1.0052 | air |  |
| 25 | sphere | infinity | -1.3996 | air | stop |
| 26 | sphere | 2.4222 | -0.9599 | 1.59551 / 39.24 |  |
| 27 | sphere | -8.3222 | -1.3047 | 1.497 / 81.61 |  |
| 28 | sphere | 4.4839 | -0.066 | air |  |
| 29 | sphere | 85.3914 | -1.4995 | 1.497 / 81.61 |  |
| 30 | sphere | 4.1432 | -1.3628 | air |  |
| 31 | sphere | -8.7165 | -1.0317 | 1.6968 / 55.53 |  |
| 32 | sphere | -232.6726 | -2.5805 | air |  |
| 33 | sphere | infinity | -5.8694 | 1.51633 / 64.14 | plane plate |
| 34 | sphere | infinity | 0.00425028 | air |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.5462485889 | -1.110299279673E-03 | 9.853125147234E-04 | -5.340623949575E-05 | -5.554493334923E-05 | 5.936735189476E-06 | 1.247918043068E-06 | -1.940741592492E-07 | -1.325503230163E-08 | 3.196297099607E-09 | 4.433900782206E-11 | -3.017604344768E-11 | 4.303276651765E-13 | 1.657942160189E-13 | -5.177883363366E-15 | -4.934684770072E-16 | 2.096055566634E-17 | 6.155439310878E-19 | -3.104398731658E-20 |
| 2 | 124.7784966106 | 1.24305135035E-01 | -4.114883950985E-01 | 2.932957431451E-01 | -1.270257471454E-02 | -9.089852238351E-02 | 3.422172060134E-02 | 1.186406076485E-02 | -9.442086366085E-03 | 9.13107489525E-05 | 1.179309930794E-03 | -1.9362422773E-04 | -7.102661860693E-05 | 2.153612499748E-05 | 1.371378013999E-06 | -1.003473934124E-06 | 4.572518925574E-08 | 1.765308217186E-08 | -1.8142613843E-09 |
| 3 | -0.1739430404 | 1.347031859684E-01 | -4.719930934516E-01 | 2.759131366671E-01 | 1.801839195316E-01 | -2.772749437989E-01 | 3.818646733702E-02 | 8.70940584366E-02 | -2.887991910981E-02 | -1.635712007709E-02 | 7.638294318489E-03 | 1.79807064315E-03 | -1.079032031457E-03 | -1.171672260454E-04 | 8.839117425316E-05 | 3.979390911246E-06 | -3.895093433468E-06 | -5.517685381523E-08 | 7.208734111971E-08 |
| 12 | 0 | -1.120338685336E-03 | 5.10857479289E-03 | -2.502754962011E-02 | 1.148003884383E-02 | 8.013070525196E-03 | -7.190622966439E-03 | -4.966059196243E-04 | 1.853633733967E-03 | -2.737683818921E-04 | -2.313114612633E-04 | 6.638935184335E-05 | 1.345975636091E-05 | -6.480284965266E-06 | -1.409148117761E-07 | 3.008457285498E-07 | -1.919538759353E-08 | -5.474052183971E-09 | 6.206471619978E-10 |
| 13 | 0 | 4.15783207396E-03 | -1.195520896409E-02 | -5.292791560705E-03 | 1.762135069895E-03 | 3.134044758392E-03 | -1.011467238451E-03 | -9.947809154677E-04 | 4.804289257095E-04 | 9.954191921214E-05 | -8.513764158623E-05 | 9.167633544722E-07 | 7.152599990976E-06 | -8.427115834461E-07 | -2.75156538521E-07 | 5.606206842954E-08 | 2.649196235972E-09 | -1.193725020449E-09 | 6.352358997404E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 |
| image | distance of the paraxial image from surface 32, with the glass plates counted as air (thickness divided by index) |  | 6.45 | mm | 0.02 | printed | Table 5, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 32 is printed as 2.3805. With 2.5805 the printed back
  focal length of 6.45 comes out, the image lies on the last surface, and the picture is sharp.
- The patent scales all lengths so that the focal length is 1.
- The light from the screen meets the system in the order of the table. The patent counts distances
  before the mirror as negative. Here all signs of radii, distances and aspheric terms are reversed,
  so that the light starts in the positive direction, as usual.
- The patent writes KA where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The light makes a real image inside the system. A usual sign rule makes the focal length negative.
  The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
