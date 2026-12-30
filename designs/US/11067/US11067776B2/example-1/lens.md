# Projection lens with an image inside, 19 elements, 1 mm, f/1.6

- lens: US11067776B2/example-1
- source: US11067776B2
- example: Example 1, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 71.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 71.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 114.8207 from surface 1.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.7691 | 0.7946 | 1.53158 / 55.08 | asphere |
| 2 | -7.5547 | 3.3334 | air | asphere |
| 3 | 15.3024 | 0.4315 | 1.834 / 37.16 |  |
| 4 | 4.6701 | 2.184 | air |  |
| 5 | 21.5103 | 0.2648 | 1.83481 / 42.72 |  |
| 6 | 4.2779 | 5.0253 | air |  |
| 7 | -6.6496 | 2.644 | 1.63854 / 55.38 |  |
| 8 | -12.281 | 0.4627 | air |  |
| 9 | 87.2903 | 2.0804 | 1.48749 / 70.44 |  |
| 10 | -7.9454 | 2.6908 | air |  |
| 11 | 14.5135 | 0.8405 | 1.80518 / 25.46 |  |
| 12 | 62.2019 | 10.2968 | air |  |
| 13 | 12.2598 | 3.0899 | 1.58913 / 61.13 |  |
| 14 | -7.2516 | 0.2576 | 1.80518 / 25.46 |  |
| 15 | infinity | 0.0869 | air |  |
| 16 | 54.2158 | 0.277 | 1.84667 / 23.79 |  |
| 17 | 6.9807 | 3.7041 | 1.497 / 81.61 |  |
| 18 | -10.0386 | 0.1315 | air |  |
| 19 | -12.7673 | 1.0037 | 1.51007 / 56.24 | asphere |
| 20 | -6.5454 | 15.1376 | air | asphere |
| 21 | 41.3155 | 2.7869 | 1.5168 / 64.20 |  |
| 22 | -15.5678 | 10.9335 | air |  |
| 23 | -6.6416 | 0.9627 | 1.51007 / 56.24 | asphere |
| 24 | -6.2192 | 4.4619 | air | asphere |
| 25 | 20.9134 | 2.561 | 1.8061 / 40.95 |  |
| 26 | -7.7034 | 0.272 | 1.80518 / 25.46 |  |
| 27 | -20.2406 | 4.672 | air |  |
| 28 | infinity | 0.9473 | air | stop |
| 29 | -4.7211 | 0.2874 | 1.84667 / 23.79 |  |
| 30 | 15.301 | 0.1139 | air |  |
| 31 | 45.4638 | 1.7467 | 1.48749 / 70.44 |  |
| 32 | -5.6918 | 1.8307 | air |  |
| 33 | infinity | 2.1403 | 1.48749 / 70.44 |  |
| 34 | -6.2553 | 0.0481 | air |  |
| 35 | 10.2505 | 1.2309 | 1.80518 / 25.46 |  |
| 36 | 106.2585 | 2.8698 | air |  |
| 37 | infinity | 7.5632 | 1.5168 / 64.20 | plane plate |
| 38 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.585747471 | 3.679301621473E-02 | 1.069821274547E-03 | -1.989694376873E-03 | 1.687893469734E-04 | 3.869010682476E-05 | -5.758063395038E-06 | -4.086204219635E-07 | 1.011705527669E-07 | 1.117900057303E-09 | -1.013851682207E-09 | 1.949790302277E-11 | 5.93073656844E-12 | -2.269581422374E-13 | -1.871891143278E-14 | 1.001020858432E-15 | 2.230317422502E-17 | -1.692144325241E-18 | 1.185964528401E-20 |
| 2 | -4.045904939 | 4.504218568843E-02 | -1.60403118404E-02 | 9.657333681444E-03 | -3.610959526651E-03 | 6.085985979555E-04 | -1.912634137375E-05 | -7.316083915146E-06 | 9.010171300917E-07 | -6.099334319771E-08 | 1.001725600557E-08 | -3.634955247556E-10 | -1.533862254589E-10 | 1.065399857358E-12 | 4.624898548275E-12 | -6.251936281803E-13 | 3.505027866598E-14 | -8.399688216104E-16 | 5.1162824311E-18 |
| 19 | -4.157996797 | 0 | -2.966211871307E-04 | 5.866228221438E-05 | 2.53705968554E-04 | -1.333167026742E-04 | -6.151584402159E-06 | 1.649928785226E-05 | -1.939136206339E-06 | -1.040882470435E-06 | 2.139437926399E-07 | 3.997085481423E-08 | -1.087810839552E-08 | -9.586961177685E-10 | 3.181123966824E-10 | 1.337021757293E-11 | -5.238902191532E-12 | -8.283537797371E-14 | 3.810033353715E-14 |
| 20 | -0.354414989 | 0 | 5.800662137185E-04 | 5.971874049372E-04 | 2.76381429546E-05 | -1.190570325242E-04 | 7.248817182754E-06 | 1.428856925807E-05 | -2.222779148699E-06 | -1.014050617689E-06 | 2.154761400695E-07 | 4.351559295964E-08 | -1.088078749996E-08 | -1.115269686328E-09 | 3.125782491794E-10 | 1.571876563435E-11 | -4.879572741802E-12 | -9.363171300266E-14 | 3.233995721888E-14 |
| 23 | 0.026092725 | 0 | 9.542555804871E-04 | 2.527169488337E-04 | 1.827817770489E-05 | -2.437364683301E-05 | -4.466855764988E-06 | 1.538212582545E-06 | 6.518516339843E-07 | -7.559138875278E-08 | -5.143890640663E-08 | 2.734357004296E-09 | 2.371898183114E-09 | -6.101290334854E-11 | -6.501807226437E-11 | 6.743292010518E-13 | 9.927832839432E-13 | -2.306661909929E-15 | -6.530456465698E-15 |
| 24 | -0.037751074 | 0 | 9.271664997992E-04 | 5.955986921711E-05 | 1.19435993197E-04 | -2.636655327168E-05 | -1.929907758153E-05 | 5.794126973165E-06 | 1.256698492245E-06 | -5.084567620357E-07 | -3.783995669227E-08 | 2.386002891455E-08 | 2.320764137479E-10 | -6.338935053261E-10 | 1.734281946141E-11 | 9.012519830064E-12 | -4.67371358274E-13 | -5.335070654889E-14 | 3.763085618125E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
